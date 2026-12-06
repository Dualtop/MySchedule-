import json, os, sys, base64, datetime, webbrowser, urllib.request, urllib.error
from urllib.parse import urlencode, urlparse, parse_qs
from http.server import BaseHTTPRequestHandler, HTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(HERE, "canvas_config.json")
OUTPUT_PATH = os.path.join(HERE, "canvas_export.json")


def load_config():
    if not os.path.exists(CONFIG_PATH):
        sys.exit(
            "No canvas_config.json found next to this script.\n"
            "See the setup instructions at the top of canvas_sync.py."
        )
    with open(CONFIG_PATH, encoding="utf-8") as f:
        return json.load(f)


def save_config(cfg):
    with open(CONFIG_PATH, "w", encoding="utf-8") as f:
        json.dump(cfg, f, indent=2)


# ======================================================================
# CANVAS
# ======================================================================
def canvas_configured(cfg):
    return bool(cfg.get("base_url") and cfg.get("token") and cfg.get("course_map"))


def canvas_api_get_all(base_url, token, path, params=None):
    items, url = [], base_url.rstrip("/") + path
    if params:
        url += "?" + urlencode(params)
    while url:
        req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}"})
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                items.extend(json.loads(resp.read().decode("utf-8")))
                link = resp.headers.get("Link", "")
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "ignore")[:300]
            sys.exit(f"Canvas returned {e.code} for {path}: {detail}")
        url = None
        for part in link.split(","):
            if 'rel="next"' in part:
                url = part.split(";")[0].strip().strip("<>")
    return items


def sync_canvas(cfg):
    """Returns (assignments, categories_by_course).

    WHY THE CATEGORY MATTERS
    Canvas already knows which assignment group every assignment belongs to, and
    what each group is worth. Earlier versions of this script dropped both, so
    the dashboard had to guess the category from the assignment's NAME — which
    cannot work. "Sep 9" is an exit ticket and "DIQ 2 (Ch 4)" is a drop-in
    query, and no amount of string matching gets there. The result was that
    nearly everything landed in whichever category happened to be listed first.

    So: fetch the assignment groups once per course, and emit each assignment's
    real group name plus the group weights.
    """
    base, token, course_map = cfg["base_url"], cfg["token"], cfg["course_map"]
    print("Fetching your Canvas courses...")
    courses = canvas_api_get_all(base, token, "/api/v1/courses",
                                  {"enrollment_state": "active", "per_page": 50})
    out, matched, skipped = [], [], []
    cats_by_course = {}
    for course in courses:
        name = course.get("name") or course.get("course_code") or ""
        code = next((c for k, c in course_map.items()
                     if k.strip().lower() in name.strip().lower()), None)
        if not code:
            skipped.append(name)
            continue
        matched.append(f"{name}  ->  {code}")
        print(f"  {name} ({code})...")

        # Assignment groups: id -> (name, weight). group_weight is only
        # meaningful when the course actually weights by group; when it does
        # not, Canvas reports 0 and the dashboard keeps whatever weighting you
        # entered by hand rather than overwriting it with zeros.
        groups = {}
        for g in canvas_api_get_all(base, token,
                                    f"/api/v1/courses/{course['id']}/assignment_groups",
                                    {"per_page": 100}):
            groups[g.get("id")] = {
                "name": (g.get("name") or "").strip() or "Ungrouped",
                "weight": g.get("group_weight"),
                "position": g.get("position"),
            }
        weighted = any((g.get("weight") or 0) > 0 for g in groups.values())
        if groups:
            cats_by_course[code] = [
                {"name": g["name"], "weight": (g["weight"] if weighted else None)}
                for g in sorted(groups.values(), key=lambda x: (x.get("position") or 0))
            ]
            print(f"    {len(groups)} assignment group(s)"
                  + ("" if weighted else ", course is not weighted by group"))

        for a in canvas_api_get_all(base, token, f"/api/v1/courses/{course['id']}/assignments",
                                     {"per_page": 100, "include[]": "submission", "order_by": "due_at"}):
            sub = a.get("submission") or {}
            grp = groups.get(a.get("assignment_group_id")) or {}
            out.append({
                "class": code, "name": a.get("name", "Untitled"),
                "due": (a.get("due_at") or "")[:10], "time": (a.get("due_at") or "")[11:16],
                "url": a.get("html_url", ""), "points_possible": a.get("points_possible"),
                "score": sub.get("score"), "submitted": bool(sub.get("submitted_at")),
                "canvas_id": a.get("id"),
                # The authoritative category. The dashboard only falls back to
                # guessing from the name when this is absent.
                "category": grp.get("name") or "",
                "category_weight": grp.get("weight") if weighted else None,
            })
    print(f"  {len(out)} assignment(s) across {len(matched)} matched course(s)"
          + (f", {len(skipped)} skipped" if skipped else ""))
    return out, cats_by_course


# ======================================================================
# FITBIT
# ======================================================================
FITBIT_AUTHORIZE_URL = "https://www.fitbit.com/oauth2/authorize"
FITBIT_TOKEN_URL = "https://api.fitbit.com/oauth2/token"
FITBIT_API_BASE = "https://api.fitbit.com"
FITBIT_SCOPES = "weight sleep activity heartrate profile"
FITBIT_ACCEPT_LANGUAGE = "en_US"   # 'en_GB' for kg/metric
FITBIT_DAYS_BACK = 30
FITBIT_CHUNK_DAYS = 30


def fitbit_configured(fb):
    return bool(fb) and bool(fb.get("client_id")) and not fb["client_id"].startswith("YOUR_")


def fitbit_make_callback_handler(result_holder):
    """The page Fitbit sends the browser to after you approve access.
    result_holder is a one-item list used as a mutable box so this handler can
    report the code back to whatever started the server."""
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_GET(self):
            qs = parse_qs(urlparse(self.path).query)
            code = qs.get("code", [None])[0]
            error = qs.get("error", [None])[0]
            result_holder[0] = code or ("ERROR:" + (error or "unknown"))
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            msg = "Authorized. You can close this tab." if code else \
                  f"Fitbit returned an error: {error}. Close this tab and check the terminal."
            self.wfile.write(f"<html><body><p>{msg}</p></body></html>".encode())
    return Handler


def fitbit_capture_auth_code(redirect_uri, authorize_url):
    parsed = urlparse(redirect_uri)
    host, port = parsed.hostname, parsed.port or 80
    result = [None]
    server = HTTPServer((host, port), fitbit_make_callback_handler(result))
    print(f"Opening your browser to authorize Fitbit... (listening on {host}:{port})")
    webbrowser.open(authorize_url)
    server.handle_request()  # blocks until exactly one callback arrives
    server.server_close()
    if result[0] is None:
        sys.exit("No callback received from Fitbit.")
    if str(result[0]).startswith("ERROR:"):
        sys.exit(f"Fitbit denied authorization: {result[0][6:]}")
    return result[0]


def fitbit_authorize(fb):
    """The one-time interactive step. Mutates fb in place with fresh tokens;
    caller is responsible for saving the config afterward."""
    authorize_url = FITBIT_AUTHORIZE_URL + "?" + urlencode({
        "response_type": "code", "client_id": fb["client_id"],
        "redirect_uri": fb["redirect_uri"], "scope": FITBIT_SCOPES,
    })
    code = fitbit_capture_auth_code(fb["redirect_uri"], authorize_url)
    basic = base64.b64encode(f"{fb['client_id']}:{fb['client_secret']}".encode()).decode()
    body = urlencode({"grant_type": "authorization_code", "code": code,
                       "redirect_uri": fb["redirect_uri"], "client_id": fb["client_id"]}).encode()
    req = urllib.request.Request(FITBIT_TOKEN_URL, data=body, method="POST", headers={
        "Authorization": f"Basic {basic}", "Content-Type": "application/x-www-form-urlencoded"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            tokens = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        sys.exit(f"Fitbit token exchange failed ({e.code}): {e.read().decode('utf-8','ignore')[:400]}")
    fb["access_token"] = tokens["access_token"]
    fb["refresh_token"] = tokens["refresh_token"]
    print("Fitbit authorized.")


def fitbit_refresh(fb):
    """Refreshes the access token. Fitbit rotates the refresh token on every
    use, so the caller must save the config right after this returns —
    the old refresh token stops working the moment a new one is issued."""
    basic = base64.b64encode(f"{fb['client_id']}:{fb['client_secret']}".encode()).decode()
    body = urlencode({"grant_type": "refresh_token", "refresh_token": fb["refresh_token"]}).encode()
    req = urllib.request.Request(FITBIT_TOKEN_URL, data=body, method="POST", headers={
        "Authorization": f"Basic {basic}", "Content-Type": "application/x-www-form-urlencoded"})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            tokens = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "ignore")[:400]
        if e.code == 401:
            print("Fitbit refresh token was rejected — re-authorizing...")
            fitbit_authorize(fb)
            return fb["access_token"]
        sys.exit(f"Fitbit token refresh failed ({e.code}): {detail}")
    fb["access_token"] = tokens["access_token"]
    fb["refresh_token"] = tokens["refresh_token"]
    return fb["access_token"]


def fitbit_api_get(token, path, params=None):
    url = FITBIT_API_BASE + path
    if params:
        url += "?" + urlencode(params)
    req = urllib.request.Request(url, headers={
        "Authorization": f"Bearer {token}", "Accept-Language": FITBIT_ACCEPT_LANGUAGE})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        sys.exit(f"Fitbit returned {e.code} for {path}: {e.read().decode('utf-8','ignore')[:300]}")


def date_chunks(start, end, chunk_days):
    """Splits [start, end] into inclusive (start, end) date-string pairs no
    longer than chunk_days, so an endpoint's date-range cap being smaller or
    larger than expected never breaks the call."""
    out, cur = [], start
    one_day, max_span = datetime.timedelta(days=1), datetime.timedelta(days=chunk_days - 1)
    while cur <= end:
        chunk_end = min(cur + max_span, end)
        out.append((cur.isoformat(), chunk_end.isoformat()))
        cur = chunk_end + one_day
    return out


def sync_fitbit(cfg):
    fb = cfg.setdefault("fitbit", {})
    if not fitbit_configured(fb):
        print("No Fitbit client_id configured — skipping Fitbit.")
        return {}

    if not fb.get("refresh_token"):
        fitbit_authorize(fb)
        save_config(cfg)   # tokens must hit disk before any API call risks failing

    token = fitbit_refresh(fb)
    save_config(cfg)       # rotated refresh token saved immediately, same reason

    end = datetime.date.today()
    start = end - datetime.timedelta(days=FITBIT_DAYS_BACK - 1)
    chunks = date_chunks(start, end, FITBIT_CHUNK_DAYS)
    print(f"Fetching {FITBIT_DAYS_BACK} days of Fitbit data ({start} to {end})...")

    weight, sleep, steps, resting_hr = [], [], [], []
    for c_start, c_end in chunks:
        w = fitbit_api_get(token, f"/1/user/-/body/log/weight/date/{c_start}/{c_end}.json")
        for e in w.get("weight", []):
            weight.append({"date": e.get("date"), "weight": e.get("weight")})

        sl = fitbit_api_get(token, f"/1.2/user/-/sleep/date/{c_start}/{c_end}.json")
        for e in sl.get("sleep", []):
            if not e.get("isMainSleep", True):
                continue
            sleep.append({"date": e.get("dateOfSleep"),
                           "bed": (e.get("startTime") or "")[11:16],
                           "wake": (e.get("endTime") or "")[11:16],
                           "hours": round(e.get("minutesAsleep", 0) / 60, 2),
                           "efficiency": e.get("efficiency")})

        st = fitbit_api_get(token, f"/1/user/-/activities/steps/date/{c_start}/{c_end}.json")
        for e in st.get("activities-steps", []):
            steps.append({"date": e.get("dateTime"), "steps": int(e.get("value") or 0)})

        hr = fitbit_api_get(token, f"/1/user/-/activities/heart/date/{c_start}/{c_end}.json")
        for e in hr.get("activities-heart", []):
            rhr = (e.get("value") or {}).get("restingHeartRate")
            if rhr:
                resting_hr.append({"date": e.get("dateTime"), "bpm": rhr})

    print(f"  {len(weight)} weight, {len(sleep)} sleep, {len(steps)} steps-day(s), "
          f"{len(resting_hr)} resting-HR day(s)")
    return {"weight": weight, "sleep": sleep, "steps": steps,
            "resting_heart_rate": resting_hr,
            "fitbit_unit": "lb" if FITBIT_ACCEPT_LANGUAGE == "en_US" else "kg"}


# ======================================================================
# MAIN
# ======================================================================
def main():
    cfg = load_config()

    assignments, grade_categories = [], {}
    if canvas_configured(cfg):
        assignments, grade_categories = sync_canvas(cfg)
    else:
        print("Canvas not configured (missing base_url/token/course_map) — skipping.")

    health = sync_fitbit(cfg)   # internally saves config after any token change
    save_config(cfg)            # belt and suspenders: config is current either way

    payload = {
        "generated_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "assignments": assignments,
        # Per course: the assignment groups Canvas reports, in Canvas's own
        # order, with weights when the course is weighted by group.
        "grade_categories": grade_categories,
        **health,
    }
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)

    print()
    print(f"Wrote combined export to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

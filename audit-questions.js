/* Reports where every review question is authored and where it surfaces,
   mirroring the placement the app does, so pile-ups and questions whose
   wording assumes a fixed position are easy to spot. */
const data = require('./content.json');

let total = 0, clamped = 0, crowded = 0;
const suspicious = [];

data.lessons.forEach(lesson => {
  if (!lesson.modules) return;
  // the app appends a quiz module after the authored ones, and it can host a warm-up
  const mods = lesson.modules.concat([{ title: 'Check & complete' }]);
  const lastTarget = mods.length - 1;
  const incoming = mods.map(() => []);
  const load = mods.map(() => 0);

  mods.forEach((m, i) => {
    (m.review || []).forEach(item => {
      total++;
      const gap = item.gap || (1 + (i % 2));
      let target = Math.min(i + gap, lastTarget);
      if (target <= i) target = Math.min(i + 1, lastTarget);
      while (load[target] >= 2 && target < lastTarget) target++;
      load[target]++;
      if (target !== i + gap) clamped++;
      incoming[target].push({ from: m.title, q: item.q, moved: target - i });
      if (/^(before the practice|before you read|check:)/i.test(item.q)){
        suspicious.push(`${lesson.title} :: "${item.q.slice(0, 70)}"`);
      }
    });
  });

  const lines = [];
  incoming.forEach((list, t) => {
    if (!list.length) return;
    if (list.length > 2){ crowded++; }
    list.forEach(x => {
      lines.push(`      ${x.from}  --(+${x.moved})-->  ${mods[t].title}`);
    });
    if (list.length > 2) lines.push(`      ^^ ${list.length} questions land on "${mods[t].title}"`);
  });
  if (lines.length){
    console.log(`\n  ${lesson.title}  (${mods.length} modules)`);
    console.log(lines.join('\n'));
  }
});

console.log(`\nreview questions ${total} · clamped to the last module ${clamped} · crowded targets ${crowded}`);
if (suspicious.length){
  console.log('\nwording that assumes a fixed position:');
  suspicious.forEach(s => console.log('  ! ' + s));
}

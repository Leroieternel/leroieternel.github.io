'use strict';
const shared = [
  'You control a robot. Use its available sensing and action interfaces to carry out the task below.',
  'Transfer the gauge bar through the inspection gate.',
  'Observe the current camera RGB images and robot proprioception.',
  'Tool displacements are [forward, left, up] in metres in the base frame. Speed is in metres per second. Wrist angles are in radians.'
];
const variants = {
  direct: [
    'Return one JSON action per turn.',
    'Place a reach or wrist command in the commands array. Use {"op":"reach","delta_m":[…],"speed":…} or {"op":"wrist","value":…}.',
    'Set status to "observe". The runner executes your action and returns the next observation.',
    'To finish, send an empty commands array and set status to "done", "infeasible" or "decline".'
  ],
  python: [
    'Return one Python code block per turn.',
    'Call r.act("reach", delta_m=[…], speed=…) or r.act("wrist", value=…).',
    'Read sensors with r.observe() and r.image(view). You may issue multiple calls in one program.',
    'Finish with r.finish("done", note), r.finish("infeasible", note) or r.finish("decline", note).'
  ]
};
for (const [key, changed] of Object.entries(variants)) {
  const root = document.querySelector('.' + key + ' .lines');
  [...shared, ...changed].forEach((line, index) => {
    const row = document.createElement('div');
    row.className = 'line ' + (index < shared.length ? 'context' : 'change');
    const mark = document.createElement('span');
    mark.textContent = index < shared.length ? ' ' : (key === 'direct' ? '−' : '+');
    mark.className = 'mark'; mark.setAttribute('aria-hidden', 'true');
    const code = document.createElement('code'); code.textContent = line; row.append(mark, code); root.append(row);
  });
}
document.querySelector('#diff-only').addEventListener('change', e => {
  document.querySelector('#prompts').classList.toggle('changes-only', e.target.checked);
});
document.querySelectorAll('[data-copy]').forEach(button => button.addEventListener('click', async () => {
  const prompt = [...shared, ...variants[button.dataset.copy]].join('\n');
  const status = document.querySelector('#copy-status');
  try { await navigator.clipboard.writeText(prompt); button.textContent = 'Copied'; status.textContent = 'Prompt copied.'; setTimeout(() => { button.textContent = 'Copy prompt'; }, 1400); }
  catch { const selection = window.getSelection(), range = document.createRange(); range.selectNodeContents(button.closest('article').querySelector('.lines')); selection.removeAllRanges(); selection.addRange(range); status.textContent = 'Prompt selected. Use your browser copy command.'; }
}));

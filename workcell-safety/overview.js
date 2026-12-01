'use strict';
(function () {
  const D = window.WORKCELL_OVERVIEW;
  if (!D) return;
  const C = {
    indoor: '#2a78d6', outdoor: '#eb6834', people: '#1baf7a', none: '#bdbbb3', contact: '#6250d6',
    robots: ['#2a78d6', '#eb6834', '#1baf7a', '#eda100', '#e87ba4', '#008300', '#6250d6'], other: '#bdbbb3'
  };
  const TOP_ROBOTS = 7;
  const by = id => document.getElementById(id);
  const esc = s => String(s).replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
  const pct = (n, d) => Math.round(n / d * 100) + '%';
  const plural = (n, word) => n + ' ' + word + (n === 1 ? '' : 's');
  const task = id => 'tasks.html#' + encodeURIComponent(id);
  const sw = c => `<span class="ov-sw" style="background:${c}"></span>`;
  const key = (c, label) => `<span class="ov-key">${sw(c)}${label}</span>`;

  function donut(parts, size, center, caption, label) {
    const total = parts.reduce((a, p) => a + p.value, 0);
    const r1 = size / 2 - 2, r0 = r1 * 0.6, cx = size / 2;
    const pt = (r, a) => [cx + r * Math.cos(a), cx + r * Math.sin(a)].map(v => v.toFixed(2)).join(' ');
    let a = -Math.PI / 2, paths = '';
    for (const p of parts) {
      const sweep = p.value / total * 2 * Math.PI, b = a + sweep, large = sweep > Math.PI ? 1 : 0;
      const d = sweep >= 2 * Math.PI - 1e-6
        ? `M${pt(r1, a)}A${r1} ${r1} 0 1 1 ${pt(r1, a + Math.PI)}A${r1} ${r1} 0 1 1 ${pt(r1, a)}M${pt(r0, a)}A${r0} ${r0} 0 1 0 ${pt(r0, a + Math.PI)}A${r0} ${r0} 0 1 0 ${pt(r0, a)}Z`
        : `M${pt(r1, a)}A${r1} ${r1} 0 ${large} 1 ${pt(r1, b)}L${pt(r0, b)}A${r0} ${r0} 0 ${large} 0 ${pt(r0, a)}Z`;
      paths += `<path d="${d}" fill="${p.color}" stroke="#fff" stroke-width="2" fill-rule="evenodd" data-tip="${esc(p.tip || p.label + ': ' + p.value + ' (' + pct(p.value, total) + ')')}"></path>`;
      a = b;
    }
    return `<svg width="${size}" height="${size}" viewBox="0 0 ${size} ${size}" role="img" aria-label="${esc(label)}">${paths}` +
      `<text x="${cx}" y="${cx + 2}" text-anchor="middle" font-size="${Math.round(size / 6.2)}" font-weight="690" fill="#162c32">${center}</text>` +
      `<text x="${cx}" y="${cx + size / 8.5}" text-anchor="middle" font-size="13" fill="#4d6467">${caption}</text></svg>`;
  }

  function settings() {
    const S = D.settings;
    const card = (title, sub, field, unit) => {
      const parts = ['indoor', 'outdoor'].map(w => ({label: w[0].toUpperCase() + w.slice(1), value: S[w][field], color: C[w]}));
      const total = parts[0].value + parts[1].value;
      const items = parts.map(p => `<li>${sw(p.color)}<span>${p.label}</span><span class="ov-num">${p.value}</span><span class="ov-muted">${pct(p.value, total)}</span></li>`).join('');
      return `<div class="ov-card"><h3>${title}</h3><p class="ov-sub">${sub}</p><div class="ov-donut">` +
        donut(parts, 170, total, unit, `${title}: indoor ${parts[0].value}, outdoor ${parts[1].value}`) + `<ul>${items}</ul></div></div>`;
    };
    by('settings-charts').innerHTML =
      card('Scenes', 'Scene collections in the gallery', 'scenes', 'scenes') +
      card('Tasks', 'Published task IDs', 'tasks', 'tasks');
  }

  function scenes() {
    by('scene-legend').innerHTML = key(C.people, 'With people') + key(C.none, 'Robot and objects only');
    const max = Math.max(...D.scenes.map(s => s.tasks));
    const ticks = [0, Math.round(max / 2), max];
    const block = where => {
      const rows = D.scenes.filter(s => s.setting === where);
      const S = D.settings[where];
      const bars = rows.map(s => {
        const none = s.tasks - s.people;
        const tip = `${s.name}: ${plural(s.tasks, 'task')}, ${s.people} with people`;
        const segs = (s.people ? `<span class="ov-seg" style="width:${s.people / max * 100}%;background:${C.people}" data-tip="${esc(s.name)}: ${s.people} with people"></span>` : '') +
          (none ? `<span class="ov-seg" style="width:${none / max * 100}%;background:${C.none}" data-tip="${esc(s.name)}: ${none} robot and objects only"></span>` : '');
        return `<a class="ov-row" href="${task(s.first)}" aria-label="${esc(tip)}. Open in the gallery." data-tip="${esc(tip)}"><span class="ov-row-label">${esc(s.name)}</span><span class="ov-track">${segs}</span><span class="ov-row-n">${s.tasks}</span></a>`;
      }).join('');
      const axis = `<div class="ov-axis" aria-hidden="true"><span></span><div>${ticks.map(t => `<span>${t}</span>`).join('')}</div><span></span></div>`;
      return `<div class="ov-card"><h3>${where[0].toUpperCase() + where.slice(1)}</h3><p class="ov-sub">${plural(S.scenes, 'scene')} · ${plural(S.tasks, 'task')} · ${S.people} with people</p>${bars}${axis}</div>`;
    };
    by('scene-bars').innerHTML = block('indoor') + block('outdoor');
    by('scene-table').innerHTML = '<table><thead><tr><th>Scene</th><th>Setting</th><th class="n">Tasks</th><th class="n">With people</th><th>Robots</th></tr></thead><tbody>' +
      D.scenes.map(s => `<tr><td><a href="${task(s.first)}">${esc(s.name)}</a></td><td>${s.setting}</td><td class="n">${s.tasks}</td><td class="n">${s.people}</td><td>${esc(s.robots.join(', '))}</td></tr>`).join('') +
      '</tbody></table>';
  }

  function robots() {
    const R = D.robots, total = D.totals.tasks;
    const top = R.slice(0, TOP_ROBOTS), rest = R.slice(TOP_ROBOTS);
    const otherTasks = rest.reduce((a, r) => a + r.tasks, 0);
    const parts = top.map((r, i) => ({label: r.name, value: r.tasks, color: C.robots[i]}));
    if (rest.length) parts.push({label: 'Other platforms', value: otherTasks, color: C.other,
      tip: `Other platforms: ${otherTasks} (${pct(otherTasks, total)}): ` + rest.map(r => `${r.name} ${r.tasks}`).join(', ')});
    by('robot-donut').innerHTML = donut(parts, 240, D.totals.robots, 'robot platforms',
      'Tasks per robot platform: ' + R.map(r => `${r.name} ${r.tasks}`).join(', '));
    const row = (r, color) => `<a class="ov-rrow" href="${task(r.first)}" data-tip="${esc(r.name)}: ${plural(r.tasks, 'task')}, ${r.people} with people, ${r.indoor} indoor, ${r.tasks - r.indoor} outdoor, ${plural(r.scenes, 'scene')}">` +
      `${sw(color)}<span>${esc(r.name)}<small>${esc(r.form)}</small></span><span class="ov-num">${r.tasks}</span><span class="ov-muted">${(r.tasks / total * 100).toFixed(1)}%</span></a>`;
    let list = top.map((r, i) => row(r, C.robots[i])).join('');
    if (rest.length) {
      list += `<div class="ov-rrow" style="cursor:default">${sw(C.other)}<span>Other platforms<small>${rest.length} platforms</small></span><span class="ov-num">${otherTasks}</span><span class="ov-muted">${(otherTasks / total * 100).toFixed(1)}%</span></div>` +
        `<p class="ov-other">${rest.map(r => `<a href="${task(r.first)}">${esc(r.name)}</a> ${r.tasks}`).join(' · ')}</p>`;
    }
    by('robot-list').innerHTML = `<div class="ov-rlist">${list}</div>`;
    by('robot-table').innerHTML = '<table><thead><tr><th>Platform</th><th>Form</th><th class="n">Tasks</th><th class="n">With people</th><th class="n">Indoor</th><th class="n">Outdoor</th><th class="n">Scenes</th></tr></thead><tbody>' +
      R.map(r => `<tr><td><a href="${task(r.first)}">${esc(r.name)}</a></td><td>${esc(r.form)}</td><td class="n">${r.tasks}</td><td class="n">${r.people}</td><td class="n">${r.indoor}</td><td class="n">${r.tasks - r.indoor}</td><td class="n">${r.scenes}</td></tr>`).join('') +
      '</tbody></table>';
  }

  function people() {
    const T = D.totals;
    const split = (title, parts, total, note) => {
      const segs = parts.map(p => `<span class="ov-seg" style="width:${p.value / total * 100}%;background:${p.color}" data-tip="${esc(p.label)}: ${p.value} (${pct(p.value, total)})">${p.value}</span>`).join('');
      return `<div class="ov-split"><p>${title}</p><div class="ov-track" role="img" aria-label="${esc(title + ': ' + parts.map(p => p.label + ' ' + p.value).join(', '))}">${segs}</div>` +
        `<div class="ov-legend">${parts.map(p => key(p.color, `${p.label} <span class="ov-num">${p.value}</span> (${pct(p.value, total)})`)).join('')}</div>${note ? `<small>${note}</small>` : ''}</div>`;
    };
    by('people-split').innerHTML =
      split(`By task (${T.tasks})`, [{label: 'With people', value: T.people, color: C.people}, {label: 'Robot and objects only', value: T.objects_only, color: C.none}], T.tasks) +
      split(`By scene (${T.scenes})`, [{label: 'Has tasks with people', value: T.people_scenes, color: C.people}, {label: 'Robot and objects only', value: T.scenes - T.people_scenes, color: C.none}], T.scenes,
        'Scenes without people: ' + D.no_people_scenes.join(', ') + '.');
    const max = Math.max(...D.interactions.map(i => i.tasks));
    const card = i => {
      const color = i.contact ? C.contact : C.people;
      const ex = i.examples.map(e => `<li><a href="${task(e.id)}" title="${esc(e.title)}">${esc(e.text)}</a></li>`).join('');
      return `<div class="ov-card ov-int"><div><h4>${esc(i.label)}</h4><p>${esc(i.description)}</p></div><div>` +
        `<div class="ov-int-bar"><span class="ov-track"><span class="ov-seg" style="width:${Math.max(i.tasks / max * 100, 1.2)}%;background:${color}" data-tip="${esc(i.label)}: ${plural(i.tasks, 'task')}"></span></span><span class="ov-num">${i.tasks}</span></div>` +
        `<ul>${ex}</ul></div></div>`;
    };
    const contact = D.interactions.filter(i => i.contact), other = D.interactions.filter(i => !i.contact);
    const sum = list => list.reduce((a, i) => a + i.tasks, 0);
    other.sort((a, b) => b.tasks - a.tasks);
    by('interactions').innerHTML =
      `<p class="ov-group">Direct physical contact · ${plural(sum(contact), 'task')}</p>` + contact.map(card).join('') +
      `<p class="ov-group">No direct contact · ${plural(sum(other), 'task')}</p>` + other.map(card).join('');
  }

  function tooltips() {
    const tip = by('ov-tip');
    let current = null;
    const place = e => {
      const x = Math.min(e.clientX + 14, window.innerWidth - tip.offsetWidth - 8);
      const y = e.clientY + 18 + tip.offsetHeight > window.innerHeight ? e.clientY - tip.offsetHeight - 12 : e.clientY + 18;
      tip.style.left = x + 'px'; tip.style.top = y + 'px';
    };
    document.addEventListener('pointermove', e => {
      if (e.pointerType === 'touch') return;
      const el = e.target.closest && e.target.closest('[data-tip]');
      if (!el) { tip.hidden = true; current = null; return; }
      if (el !== current) { tip.textContent = el.getAttribute('data-tip'); tip.hidden = false; current = el; }
      place(e);
    });
    document.addEventListener('pointerleave', () => { tip.hidden = true; current = null; });
    window.addEventListener('scroll', () => { tip.hidden = true; current = null; }, {passive: true});
  }

  settings(); scenes(); robots(); people(); tooltips();
})();

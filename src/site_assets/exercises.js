// Self-correcting exercises – reads window.EXERCISES (generated from content.py)
(function () {
  'use strict';
  const LET = 'abcdefghijklmnop';
  const scores = {};

  // ---- French translations toggle
  const tog = document.getElementById('toggle-fr');
  if (tog) tog.addEventListener('click', () => {
    const hidden = document.body.classList.toggle('hide-fr');
    tog.textContent = hidden ? 'Afficher les traductions' : 'Masquer les traductions';
  });

  const norm = (s) => s.toLowerCase()
    .replace(/[’‘`]/g, "'").replace(/[“”]/g, '"')
    .replace(/\s+/g, ' ').trim()
    .replace(/[.!?;,\s]+$/, '');
  const esc = (s) => s.replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const el = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };

  function build(ex, idx) {
    const box = el('div', 'ex');
    box.appendChild(el('h3', null, ex.title_html));
    box.appendChild(el('p', 'instr', ex.instr_html));
    const checkers = []; // functions returning true/false (or null = not graded)
    const solvers = [];

    if (ex.bank) {
      const bank = el('div', 'bank');
      ex.bank.forEach((w) => bank.appendChild(el('span', null, esc(w))));
      box.appendChild(bank);
    }

    if (ex.type === 'match') {
      const opts = ex.order.map((src, pos) => `${LET[pos]}) ${ex.items[src].right_html}`);
      ex.items.forEach((it, i) => {
        const row = el('div', 'item match-row');
        row.appendChild(el('span', null, `<span class="n">${i + 1}.</span>${it.left_html}`));
        const sel = el('select');
        sel.setAttribute('aria-label', `Réponse ${i + 1}`);
        sel.appendChild(new Option('–', ''));
        ex.order.forEach((src, pos) => sel.appendChild(new Option(LET[pos], LET[pos])));
        row.appendChild(sel);
        box.appendChild(row);
        const good = LET[ex.order.indexOf(i)];
        checkers.push(() => { const ok = sel.value === good; sel.classList.toggle('ok', ok); sel.classList.toggle('ko', !ok); return ok; });
        solvers.push(() => { sel.value = good; sel.classList.add('ok'); sel.classList.remove('ko'); });
      });
      const ul = el('ul', 'match-right');
      opts.forEach((o) => ul.appendChild(el('li', null, o)));
      box.appendChild(ul);
    } else {
      ex.items.forEach((it, i) => {
        const item = el('div', 'item');
        const n = `<span class="n">${i + 1}.</span>`;
        if (ex.type === 'mcq') {
          item.appendChild(el('div', null, n + it.q_html.replace(/____/g, '<span class="blank">________</span>')));
          const opts = el('div', 'opts');
          const name = `ex${idx}-q${i}`;
          const labels = it.options.map((o, k) => {
            const lab = el('label', null, `<input type="radio" name="${name}" value="${k}">${esc(o)}`);
            opts.appendChild(lab); return lab;
          });
          item.appendChild(opts);
          checkers.push(() => {
            const c = item.querySelector('input:checked');
            labels.forEach((l) => l.classList.remove('ok', 'ko'));
            if (!c) return false;
            const ok = +c.value === it.a;
            labels[+c.value].classList.add(ok ? 'ok' : 'ko');
            return ok;
          });
          solvers.push(() => { labels[it.a].querySelector('input').checked = true; labels.forEach((l) => l.classList.remove('ok', 'ko')); labels[it.a].classList.add('ok'); });
        } else if (ex.type === 'gap') {
          const parts = it.q_html.split('____');
          const line = el('div');
          line.innerHTML = n + parts[0];
          const inp = el('input', 'inline'); inp.type = 'text'; inp.autocomplete = 'off'; inp.spellcheck = false;
          inp.setAttribute('aria-label', `Réponse ${i + 1}`);
          line.appendChild(inp);
          line.insertAdjacentHTML('beforeend', parts.slice(1).join('____'));
          item.appendChild(line);
          const sol = el('span', 'sol'); sol.hidden = true; item.appendChild(sol);
          checkers.push(() => {
            const ok = it.a.some((a) => norm(a) === norm(inp.value));
            inp.classList.toggle('ok', ok); inp.classList.toggle('ko', !ok); return ok;
          });
          solvers.push(() => { sol.textContent = '✔ ' + it.a.join(' / '); sol.hidden = false; });
          if (ex.bank) inp.addEventListener('input', () => markBank(box, ex));
        } else { // rewrite, translate
          item.appendChild(el('div', null, n + it.q_html));
          const inp = el(ex.type === 'translate' ? 'textarea' : 'input', 'full');
          if (inp.tagName === 'INPUT') inp.type = 'text';
          inp.autocomplete = 'off'; inp.spellcheck = false; inp.rows = 1;
          inp.setAttribute('aria-label', `Réponse ${i + 1}`);
          item.appendChild(inp);
          const sol = el('span', 'sol'); sol.hidden = true; item.appendChild(sol);
          if (ex.type === 'rewrite') {
            checkers.push(() => {
              const ok = it.a.some((a) => norm(a) === norm(inp.value));
              inp.classList.toggle('ok', ok); inp.classList.toggle('ko', !ok); return ok;
            });
          } else {
            // translation: lenient check against model answers, otherwise compare with the key
            checkers.push(() => {
              const v = norm(inp.value);
              const ok = it.a.some((a) => v === norm(a.replace(/\s*\([^)]*\)/g, '')) || v === norm(a.replace(/[()]/g, '')));
              inp.classList.toggle('ok', ok); inp.classList.remove('ko');
              if (!ok) { sol.textContent = 'Comparez avec le corrigé : ' + it.a.join('  /  '); sol.hidden = false; }
              return ok;
            });
          }
          solvers.push(() => { sol.textContent = '✔ ' + it.a.join('  /  '); sol.hidden = false; });
        }
        box.appendChild(item);
      });
    }

    const foot = el('div', 'ex-foot');
    const bCheck = el('button', 'btn', 'Vérifier'); bCheck.type = 'button';
    const bSol = el('button', 'btn alt', 'Solutions'); bSol.type = 'button';
    const bReset = el('button', 'btn ghost', 'Recommencer'); bReset.type = 'button';
    const score = el('span', 'score');
    foot.append(bCheck, bSol, bReset, score);
    box.appendChild(foot);

    bCheck.addEventListener('click', () => {
      const res = checkers.map((f) => f());
      const good = res.filter(Boolean).length;
      score.textContent = ex.type === 'translate'
        ? `${good} / ${res.length} identiques au corrigé – vérifiez les autres`
        : `Score : ${good} / ${res.length}`;
      scores[ex.id] = { good, total: res.length };
      updateTotal();
    });
    bSol.addEventListener('click', () => solvers.forEach((f) => f()));
    bReset.addEventListener('click', () => {
      box.querySelectorAll('input[type=text], textarea').forEach((i) => { i.value = ''; });
      box.querySelectorAll('input[type=radio]').forEach((i) => { i.checked = false; });
      box.querySelectorAll('select').forEach((s) => { s.value = ''; });
      box.querySelectorAll('.ok, .ko').forEach((e) => e.classList.remove('ok', 'ko'));
      box.querySelectorAll('.sol').forEach((s) => { s.hidden = true; });
      box.querySelectorAll('.bank span').forEach((s) => s.classList.remove('used'));
      score.textContent = ''; delete scores[ex.id]; updateTotal();
    });
    return box;
  }

  function markBank(box, ex) {
    const vals = [...box.querySelectorAll('input.inline')].map((i) => norm(i.value));
    box.querySelectorAll('.bank span').forEach((s) => {
      const w = norm(s.textContent);
      // used if an answer has the same particle(s) and a verb form starting with the same letter
      const [verb, ...parts] = w.split(' ');
      s.classList.toggle('used', vals.some((v) => {
        const [vv, ...vp] = v.split(' ');
        return vv && vv[0] === verb[0] && vp.join(' ') === parts.join(' ');
      }));
    });
  }

  function updateTotal() {
    const t = document.getElementById('total');
    if (!t) return;
    const vals = Object.values(scores);
    if (!vals.length) { t.textContent = ''; return; }
    const g = vals.reduce((a, b) => a + b.good, 0), n = vals.reduce((a, b) => a + b.total, 0);
    t.textContent = `Total des exercices vérifiés : ${g} / ${n}`;
  }

  const root = document.getElementById('ex-root');
  if (root && window.EXERCISES) window.EXERCISES.forEach((ex, i) => root.appendChild(build(ex, i)));
})();

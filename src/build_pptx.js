// Build one structured .pptx per lesson from lessons.json
const fs = require('fs');
const pptxgen = require('pptxgenjs');
const SKILL = '/root/.claude/skills/synced/0b3b6990-b66a-46a5-83f7-e9a9f604bb7d_d0cce74f-cb33-4c82-b2bf-f1c507bb8293/pptx';
const { applyTheme } = require(SKILL + '/scripts/apply_theme.js');
const lessons = JSON.parse(fs.readFileSync(__dirname + '/lessons.json', 'utf8'));
const OUT = process.argv[2] || __dirname + '/out';

const THEME = {
  name: 'Phrasal Verbs',
  headFontFace: 'Cambria', bodyFontFace: 'Calibri',
  colors: { dk1: '1B2A41', lt1: 'FFFFFF', dk2: '324A6D', lt2: 'EEF2F7', accent1: 'D9622B', accent2: '2E7D7A',
    accent3: 'F2B134', accent4: '8C9BB0', accent5: 'C8D3E1', accent6: '6B4E71', hlink: '2E7D7A', folHlink: '6B4E71' },
};
const W = 13.333, H = 7.5;

// **bold** / *italic* -> pptx runs
function runs(text, base = {}) {
  const out = []; let b = false, it = false, buf = '';
  const flush = () => { if (buf) out.push({ text: buf, options: { ...base, bold: base.bold || b, italic: base.italic || it } }); buf = ''; };
  for (let i = 0; i < text.length; i++) {
    if (text[i] === '*' && text[i + 1] === '*') { flush(); b = !b; i++; }
    else if (text[i] === '*') { flush(); it = !it; }
    else buf += text[i];
  }
  flush(); return out;
}
const strip = (t) => t.replace(/\*/g, '');
function para(text, base, last) { // runs + line break at end
  const r = runs(text, base);
  if (!last && r.length) r[r.length - 1].options.breakLine = true;
  return r;
}

function newDeck(L) {
  const pres = new pptxgen();
  pres.layout = 'LAYOUT_WIDE';
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  pres.title = `${L.num} – ${L.title}`; pres.author = 'F-X Priour';
  const C = pres.SchemeColor;
  pres.defineSlideMaster({ title: 'TITLE', background: { color: C.text1 },
    objects: [{ placeholder: { options: { name: 'kicker', type: 'body', x: 0.8, y: 2.0, w: 11.5, h: 0.5, fontSize: 16, bold: true, color: C.accent1, charSpacing: 3, margin: 0 }, text: '' } },
      { placeholder: { options: { name: 'title', type: 'title', x: 0.8, y: 2.5, w: 11.5, h: 1.6, fontSize: 48, bold: true, color: C.background1, fontFace: THEME.headFontFace, margin: 0, valign: 'top', align: 'left' }, text: '' } },
      { placeholder: { options: { name: 'sub', type: 'body', x: 0.8, y: 4.3, w: 11, h: 1.0, fontSize: 20, italic: true, color: C.accent5, margin: 0, valign: 'top' }, text: '' } }] });
  pres.defineSlideMaster({ title: 'CONTENT', background: { color: C.background1 },
    objects: [{ placeholder: { options: { name: 'title', type: 'title', x: 0.6, y: 0.35, w: 9.4, h: 0.9, fontSize: 36, bold: true, color: C.text1, fontFace: THEME.headFontFace, margin: 0, valign: 'middle', align: 'left' }, text: '' } },
      { text: { text: `Phrasal verbs · ${L.num}`, options: { x: 0.6, y: 7.0, w: 6, h: 0.3, fontSize: 10, color: C.accent4, margin: 0 } } }],
    slideNumber: { x: 12.3, y: 7.0, w: 0.5, h: 0.3, fontSize: 10, color: C.accent4, align: 'right' } });
  return { pres, C };
}

function titleSlide(pres, kicker, title, sub) {
  const s = pres.addSlide({ masterName: 'TITLE', sectionTitle: 'Introduction' });
  s.addText(kicker, { placeholder: 'kicker' });
  s.addText(title, { placeholder: 'title' });
  s.addText(sub, { placeholder: 'sub' });
  return s;
}

function card(s, C, x, y, w, h, fill) {
  s.addShape('roundRect', { x, y, w, h, rectRadius: 0.08, fill: { color: fill || C.background2 }, line: { color: fill || C.background2 } });
}
function badge(s, C, x, y, n, color) {
  s.addShape('ellipse', { x, y, w: 0.42, h: 0.42, fill: { color: color || C.accent1 }, line: { color: color || C.accent1 } });
  s.addText(String(n), { x, y, w: 0.42, h: 0.42, fontSize: 14, bold: true, color: C.background1, align: 'center', valign: 'middle', margin: 0, isTextBox: true });
}

function tableSlide(pres, C, section, title, head, rows, colW, fs = 14) {
  const s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: section });
  s.addText(strip(title), { placeholder: 'title' });
  const hdr = head.map((h) => ({ text: h, options: { bold: true, color: C.background1, fill: { color: C.text2 } } }));
  const body = rows.map((r, i) => r.map((c) => ({ text: runs(String(c).replace(/\n/g, ' – '), {}), options: { fill: { color: i % 2 ? C.background2 : C.background1 } } })));
  s.addTable([hdr, ...body], { x: 0.6, y: 1.5, w: W - 1.2, colW, fontSize: fs, color: C.text1, border: { type: 'solid', pt: 0.5, color: 'C8D3E1' }, margin: [4, 8, 4, 8], valign: 'middle' });
  return s;
}

// ------------------------------------------------------------------ INTRO deck
async function buildIntro(L) {
  const { pres, C } = newDeck(L);
  pres.addSection({ title: 'Introduction' });
  const t = titleSlide(pres, `PHRASAL VERBS · ${L.num.toUpperCase()}`, L.title, L.subtitle);
  t.addNotes(L.lead.map(strip).join('\n\n'));

  // what is it: big equation visual
  pres.addSection({ title: 'Notions' });
  let s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'Notions' });
  s.addText("Qu'est-ce qu'un phrasal verb ?", { placeholder: 'title' });
  const eq = [['give', 'donner'], ['+', ''], ['up', 'vers le haut'], ['=', ''], ['give up', 'abandonner !']];
  let x = 0.9;
  eq.forEach(([a, b], i) => {
    const wd = (a === '+' || a === '=') ? 0.8 : (i === 4 ? 3.2 : 2.4);
    if (wd > 1) { card(s, C, x, 1.9, wd, 1.9, i === 4 ? C.accent1 : C.background2);
      s.addText(a, { x, y: 2.05, w: wd, h: 0.9, fontSize: 36, bold: true, fontFace: THEME.headFontFace, color: i === 4 ? C.background1 : C.text1, align: 'center', margin: 0, isTextBox: true });
      s.addText(b, { x, y: 2.95, w: wd, h: 0.6, fontSize: 18, italic: true, color: i === 4 ? C.background1 : C.text2, align: 'center', margin: 0, isTextBox: true });
    } else s.addText(a, { x, y: 1.9, w: wd, h: 1.9, fontSize: 40, bold: true, color: C.accent4, align: 'center', valign: 'middle', margin: 0, isTextBox: true });
    x += wd + 0.25;
  });
  s.addText([...para('Verbe + **particule** (adverbe ou préposition) = **une seule unité de sens**,', { fontSize: 20, color: C.text1 }),
    ...para('souvent traduite en français par **un seul verbe**.', { fontSize: 20, color: C.text1 }, true)],
  { x: 0.9, y: 4.4, w: 11.5, h: 1.2, margin: 0, isTextBox: true });
  s.addText(runs('*find out* = découvrir   ·   *look after* = s\'occuper de   ·   *run out of* = manquer de', { fontSize: 18, color: C.text2 }),
    { x: 0.9, y: 5.7, w: 11.5, h: 0.6, margin: 0, isTextBox: true });

  // three degrees: 3 cards
  const sec2 = L.sections[1];
  const degrees = sec2.blocks.find((b) => b[0] === 'table')[2];
  s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'Notions' });
  s.addText('Trois degrés de sens', { placeholder: 'title' });
  degrees.forEach((r, i) => {
    const cx = 0.6 + i * 4.1;
    card(s, C, cx, 1.6, 3.85, 4.9);
    badge(s, C, cx + 0.3, 1.85, i + 1, [C.accent2, C.accent3, C.accent1][i]);
    s.addText(strip(r[0]), { x: cx + 0.85, y: 1.83, w: 2.8, h: 0.46, fontSize: 22, bold: true, fontFace: THEME.headFontFace, color: C.text1, margin: 0, valign: 'middle', isTextBox: true });
    s.addText(r[1], { x: cx + 0.3, y: 2.5, w: 3.3, h: 1.3, fontSize: 16, color: C.text2, margin: 0, valign: 'top', isTextBox: true });
    const exs = r[2].split('\n');
    s.addText(exs.flatMap((e, k) => para(e, { fontSize: 16, color: C.text1 }, k === exs.length - 1)),
      { x: cx + 0.3, y: 3.9, w: 3.3, h: 2.4, margin: 0, valign: 'top', paraSpaceAfter: 10, isTextBox: true });
  });
  s.addNotes(strip(sec2.blocks.find((b) => b[0] === 'tip')[2]));

  // particles table
  const sec3 = L.sections[2].blocks.find((b) => b[0] === 'table');
  tableSlide(pres, C, 'Notions', 'Le sens de base des particules', sec3[1], sec3[2], [1.9, 5.0, W - 1.2 - 6.9], 14);

  // four types: 2x2 cards
  pres.addSection({ title: 'Grammaire' });
  const types = L.sections[3].blocks.find((b) => b[0] === 'table')[2];
  s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'Grammaire' });
  s.addText('Quatre types de phrasal verbs', { placeholder: 'title' });
  types.forEach((r, i) => {
    const cx = 0.6 + (i % 2) * 6.15, cy = 1.5 + Math.floor(i / 2) * 2.7;
    card(s, C, cx, cy, 5.95, 2.5);
    badge(s, C, cx + 0.25, cy + 0.25, 'ABCD'[i]);
    s.addText(strip(r[0]).slice(3), { x: cx + 0.85, y: cy + 0.22, w: 4.9, h: 0.48, fontSize: 20, bold: true, color: C.text1, margin: 0, valign: 'middle', isTextBox: true });
    s.addText(runs(r[1], { fontSize: 15, color: C.text2 }), { x: cx + 0.3, y: cy + 0.85, w: 5.4, h: 0.7, margin: 0, valign: 'top', isTextBox: true });
    const exs = r[2].split('\n');
    s.addText(exs.flatMap((e, k) => para(e, { fontSize: 16, color: C.text1 }, k === exs.length - 1)), { x: cx + 0.3, y: cy + 1.55, w: 5.4, h: 0.8, margin: 0, valign: 'top', isTextBox: true });
  });

  // pronoun rule
  s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'Grammaire' });
  s.addText("La règle d'or du pronom", { placeholder: 'title' });
  const cols = [
    ['Séparable', C.accent2, ['*Turn off the light.*', '*Turn the light off.*', '*Turn **it** off.*   ✔', '*Turn off it.*   ✘']],
    ['Inséparable', C.accent1, ['*Look after the kids.*', '*Look after **them**.*   ✔', '*Look them after.*   ✘', '*Get on with **it**!*   ✔']],
  ];
  cols.forEach(([h, col, items], i) => {
    const cx = 0.6 + i * 6.15;
    s.addShape('roundRect', { x: cx, y: 1.5, w: 5.95, h: 0.7, rectRadius: 0.08, fill: { color: col }, line: { color: col } });
    s.addText(h, { x: cx, y: 1.5, w: 5.95, h: 0.7, fontSize: 24, bold: true, color: C.background1, align: 'center', valign: 'middle', margin: 0, isTextBox: true });
    card(s, C, cx, 2.35, 5.95, 3.2);
    s.addText(items.flatMap((e, k) => para(e, { fontSize: 22, color: C.text1 }, k === items.length - 1)), { x: cx + 0.4, y: 2.55, w: 5.2, h: 2.8, margin: 0, valign: 'top', paraSpaceAfter: 12, isTextBox: true });
  });
  s.addText(runs('Avec un verbe **séparable**, le **pronom** COD se place **obligatoirement entre le verbe et la particule**.', { fontSize: 18, color: C.text1 }),
    { x: 0.6, y: 5.8, w: 12.1, h: 0.8, margin: 0, isTextBox: true });
  const tipTo = L.sections[3].blocks.filter((b) => b[0] === 'tip')[1];
  s.addNotes(strip(tipTo[1] + ' – ' + tipTo[2]));

  // pronunciation
  s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'Grammaire' });
  s.addText('Où est l\'accent ?', { placeholder: 'title' });
  const pr = [['She gave UP.', 'particule accentuée'], ['Turn it OFF.', 'particule accentuée'], ['She LOOKED at him.', 'préposition non accentuée'], ['a GETaway · a BREAKdown', 'nom : 1re syllabe accentuée']];
  pr.forEach(([a, b], i) => {
    const cy = 1.55 + i * 1.3;
    card(s, C, 0.6, cy, 12.1, 1.1);
    const parts = a.split(/([A-Z]{2,})/).filter(Boolean).map((p) => ({ text: p, options: /^[A-Z]{2,}$/.test(p) ? { bold: true, color: C.accent1 } : { color: C.text1 } }));
    s.addText(parts, { x: 1.0, y: cy, w: 7.2, h: 1.1, fontSize: 28, fontFace: THEME.headFontFace, valign: 'middle', margin: 0, isTextBox: true });
    s.addText(b, { x: 8.3, y: cy, w: 4.2, h: 1.1, fontSize: 18, italic: true, color: C.text2, valign: 'middle', margin: 0, isTextBox: true });
  });

  // register
  pres.addSection({ title: 'Usage' });
  const reg = L.sections[5].blocks.find((b) => b[0] === 'table');
  s = tableSlide(pres, C, 'Usage', 'Registre : courant ou formel ?', reg[1], reg[2], [3.6, 4.0, W - 1.2 - 7.6], 15);
  s.addNotes(strip(L.sections[5].blocks[0][1]));

  // learning tips
  s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'Usage' });
  s.addText('Comment les apprendre ?', { placeholder: 'title' });
  const tips = L.sections[6].blocks[0][1];
  tips.forEach((tp, i) => {
    const cx = 0.6 + (i % 2) * 6.15, cy = 1.5 + Math.floor(i / 2) * 1.75;
    card(s, C, cx, cy, 5.95, 1.55);
    badge(s, C, cx + 0.25, cy + 0.25, i + 1, C.accent2);
    s.addText(runs(tp, { fontSize: 15, color: C.text1 }), { x: cx + 0.85, y: cy + 0.18, w: 4.9, h: 1.2, margin: 0, valign: 'top', isTextBox: true });
  });
  const file = `${OUT}/PV_00_intro.pptx`;
  await pres.writeFile({ fileName: file }); await applyTheme(file, THEME); console.log('wrote', file);
}

// ------------------------------------------------------------------ GET deck
async function buildGet(L) {
  const { pres, C } = newDeck(L);
  pres.addSection({ title: 'Introduction' });
  const t = titleSlide(pres, `PHRASAL VERBS · ${L.num.toUpperCase()}`, L.title, L.subtitle);
  t.addNotes(L.lead.map(strip).join('\n\n'));

  // get alone
  let s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'Introduction' });
  s.addText('GET : le verbe à tout faire', { placeholder: 'title' });
  const alone = [['obtenir', 'I got a new phone.'], ['recevoir', 'Did you get my message?'], ['devenir', "It's getting cold."], ['arriver', 'We got home at ten.'], ['aller chercher', "I'll get the ball."], ['comprendre', 'Do you get it?']];
  alone.forEach(([fr, en], i) => {
    const cx = 0.6 + (i % 3) * 4.1, cy = 1.6 + Math.floor(i / 3) * 2.55;
    card(s, C, cx, cy, 3.85, 2.3);
    s.addText(fr, { x: cx + 0.3, y: cy + 0.3, w: 3.3, h: 0.7, fontSize: 26, bold: true, fontFace: THEME.headFontFace, color: C.accent1, margin: 0, isTextBox: true });
    s.addText(en, { x: cx + 0.3, y: cy + 1.1, w: 3.3, h: 0.9, fontSize: 18, italic: true, color: C.text1, margin: 0, valign: 'top', isTextBox: true });
  });

  // types legend
  s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'Introduction' });
  s.addText('Rappel : les quatre types', { placeholder: 'title' });
  L.legend.forEach(([k, v], i) => {
    const cx = 0.6 + (i % 2) * 6.15, cy = 1.6 + Math.floor(i / 2) * 2.6;
    card(s, C, cx, cy, 5.95, 2.35);
    s.addText(k, { x: cx + 0.3, y: cy + 0.3, w: 1.2, h: 1.2, fontSize: 60, bold: true, fontFace: THEME.headFontFace, color: C.accent1, margin: 0, valign: 'middle', isTextBox: true });
    s.addText(runs(v, { fontSize: 20, color: C.text1 }), { x: cx + 1.6, y: cy + 0.3, w: 4.1, h: 1.75, margin: 0, valign: 'middle', isTextBox: true });
  });

  // verbs
  pres.addSection({ title: 'Les 19 phrasal verbs' });
  L.verbs.forEach((v, idx) => {
    const sl = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'Les 19 phrasal verbs' });
    sl.addText([{ text: `${idx + 1}  `, options: { color: C.accent4 } }, { text: v.head.toUpperCase(), options: {} }], { placeholder: 'title' });
    sl.addShape('roundRect', { x: 9.9, y: 0.5, w: 2.83, h: 0.6, rectRadius: 0.08, fill: { color: C.text2 }, line: { color: C.text2 } });
    sl.addText(`type ${v.type}`, { x: 9.9, y: 0.5, w: 2.83, h: 0.6, fontSize: 16, bold: true, color: C.background1, align: 'center', valign: 'middle', margin: 0, isTextBox: true });
    sl.addText(v.pattern, { x: 0.6, y: 1.2, w: 12, h: 0.4, fontSize: 16, italic: true, color: C.text2, margin: 0, isTextBox: true });
    const n = v.meanings.length;
    const cols = n === 1 ? 1 : 2, rows = Math.ceil(n / cols);
    const top = 1.8, bottom = (v.note && rows <= 2) ? 5.9 : 6.75;
    const gapY = 0.18, ch = (bottom - top - gapY * (rows - 1)) / rows, cw = cols === 1 ? 12.1 : 5.95;
    const big = rows <= 2;
    v.meanings.forEach((m, j) => {
      const cx = 0.6 + (j % cols) * 6.15, cy = top + Math.floor(j / cols) * (ch + gapY);
      card(sl, C, cx, cy, cw, ch);
      badge(sl, C, cx + 0.2, cy + 0.16, j + 1);
      const tr = runs(m.tr, { bold: true, color: C.text1, fontSize: big ? 18 : 15 });
      if (m.tag) tr.push({ text: `  ${m.tag}`, options: { color: C.accent1, fontSize: 12, italic: true } });
      sl.addText(tr, { x: cx + 0.75, y: cy + 0.1, w: cw - 0.95, h: big ? 0.75 : 0.5, margin: 0, valign: 'middle', isTextBox: true });
      const [en, fr] = m.ex[0];
      const exRuns = runs(en, { italic: true, color: C.text1, fontSize: big ? 16 : 14 });
      if (big) { exRuns[exRuns.length - 1].options.breakLine = true; exRuns.push({ text: fr, options: { color: C.accent4, fontSize: 13 } }); }
      sl.addText(exRuns, { x: cx + 0.75, y: cy + (big ? 0.88 : 0.6), w: cw - 0.95, h: ch - (big ? 1.05 : 0.65), margin: 0, valign: 'top', isTextBox: true });
    });
    if (v.note && rows <= 2) sl.addText([{ text: 'À noter : ', options: { bold: true, color: C.accent2 } }, ...runs(v.note, { color: C.text1 })],
      { x: 0.6, y: 6.0, w: 12.1, h: 0.8, fontSize: 15, margin: 0, valign: 'top', isTextBox: true });
    const notes = v.meanings.map((m, j) => `${j + 1}. ${strip(m.tr)}${m.tag ? ' [' + m.tag + ']' : ''}\n` + m.ex.map(([e, f]) => `   ${strip(e)} – ${f}`).join('\n')).join('\n');
    sl.addNotes(notes + (v.note ? '\n\nÀ noter : ' + strip(v.note) : '') + (v.also ? '\nMot dérivé : ' + strip(v.also) : ''));
  });

  // boxes
  pres.addSection({ title: 'À retenir' });
  s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'À retenir' });
  s.addText('Transports : on / off ou in / out of ?', { placeholder: 'title' });
  const tcols = [['get on / get off', C.accent2, 'bus · train · avion · bateau · vélo · moto · cheval', ['She got on the bus.', 'He got off his bike.']],
    ['get in(to) / get out of', C.accent1, 'voiture · taxi · petit bateau · ascenseur', ['She got into the taxi.', 'He got out of the car.']]];
  tcols.forEach(([h, col, what, exs], i) => {
    const cx = 0.6 + i * 6.15;
    s.addShape('roundRect', { x: cx, y: 1.6, w: 5.95, h: 0.8, rectRadius: 0.08, fill: { color: col }, line: { color: col } });
    s.addText(h, { x: cx, y: 1.6, w: 5.95, h: 0.8, fontSize: 26, bold: true, fontFace: THEME.headFontFace, color: C.background1, align: 'center', valign: 'middle', margin: 0, isTextBox: true });
    card(s, C, cx, 2.55, 5.95, 3.6);
    s.addText(what, { x: cx + 0.4, y: 2.8, w: 5.2, h: 1.2, fontSize: 20, bold: true, color: C.text1, margin: 0, valign: 'top', isTextBox: true });
    s.addText(exs.flatMap((e, k) => para(`*${e}*`, { fontSize: 20, color: C.text2 }, k === exs.length - 1)), { x: cx + 0.4, y: 4.2, w: 5.2, h: 1.6, margin: 0, valign: 'top', paraSpaceAfter: 8, isTextBox: true });
  });
  s.addText('On est « dessus » / on peut s\'y tenir debout  ↔  on y entre en se baissant', { x: 0.6, y: 6.35, w: 12.1, h: 0.5, fontSize: 16, italic: true, color: C.text2, margin: 0, align: 'center', isTextBox: true });

  s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'À retenir' });
  s.addText('Anglais britannique ou américain ?', { placeholder: 'title' });
  const ukus = [['UK', ['get on (with sb)', 'get round', 'Get away!  (= Sans blague !)']], ['US', ['get along (with sb)', 'get around', 'Get out (of here)!  (= Sans blague !)']]];
  ukus.forEach(([h, items], i) => {
    const cx = 0.6 + i * 6.15;
    card(s, C, cx, 1.6, 5.95, 4.4);
    s.addText(h, { x: cx + 0.4, y: 1.8, w: 5, h: 1.0, fontSize: 54, bold: true, fontFace: THEME.headFontFace, color: i ? C.accent2 : C.accent1, margin: 0, isTextBox: true });
    s.addText(items.map((e, k) => ({ text: e, options: { bullet: true, breakLine: k < items.length - 1 } })), { x: cx + 0.4, y: 3.0, w: 5.2, h: 2.7, fontSize: 22, color: C.text1, margin: 0, valign: 'top', paraSpaceAfter: 10, isTextBox: true });
  });
  s.addText('Les deux formes sont comprises partout.', { x: 0.6, y: 6.2, w: 12.1, h: 0.5, fontSize: 18, italic: true, color: C.text2, margin: 0, isTextBox: true });

  tableSlide(pres, C, 'À retenir', 'Pour aller plus loin', ['Phrasal verb', 'Sens', 'Exemple'],
    L.bonus.map(([a, b, c]) => [`**${a}**`, b, c]), [2.9, 4.6, W - 1.2 - 7.5], 15);

  const file = `${OUT}/PV_01_get.pptx`;
  await pres.writeFile({ fileName: file }); await applyTheme(file, THEME); console.log('wrote', file);
}

(async () => { await buildIntro(lessons[0]); await buildGet(lessons[1]); })();

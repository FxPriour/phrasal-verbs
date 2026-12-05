// Build student + answer-key .docx files for each lesson from lessons.json
const fs = require('fs');
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType,
  ShadingType, BorderStyle, AlignmentType, HeadingLevel, PageBreak, Footer,
  PageNumber, LevelFormat,
} = require('docx');

const lessons = JSON.parse(fs.readFileSync(__dirname + '/lessons.json', 'utf8'));
const OUT = process.argv[2] || __dirname + '/out';
fs.mkdirSync(OUT, { recursive: true });

const FONT = 'Calibri';
const BLUE = '1F4E79', ORANGE = 'C55A11', GREY = '595959', LIGHT = 'EAF1F8', SOFT = 'FFF4E5';
const PAGE_W = 11906, MARGIN = 1134, TW = PAGE_W - 2 * MARGIN; // A4, 2 cm margins

// --- mini markup parser: **bold**, *italic* (nestable) -> TextRuns
function runs(text, base = {}) {
  const out = [];
  let bold = false, ital = false, buf = '';
  const flush = () => {
    if (buf) out.push(new TextRun({ text: buf, font: FONT, ...base,
      bold: base.bold || bold, italics: base.italics || ital }));
    buf = '';
  };
  for (let i = 0; i < text.length; i++) {
    if (text[i] === '*' && text[i + 1] === '*') { flush(); bold = !bold; i++; }
    else if (text[i] === '*') { flush(); ital = !ital; }
    else buf += text[i];
  }
  flush();
  return out;
}
const strip = (t) => t.replace(/\*/g, '');

function P(text, opts = {}, base = {}) {
  return new Paragraph({ children: runs(text, base), spacing: { after: 100, line: 276 }, ...opts });
}
function lines(text, opts = {}, base = {}) {
  return text.split('\n').map((l) => P(l, opts, base));
}
function H(text, level) {
  return new Paragraph({ heading: level, children: [new TextRun({ text: strip(text), font: FONT })] });
}

const border = { style: BorderStyle.SINGLE, size: 4, color: 'BFBFBF' };
const borders = { top: border, bottom: border, left: border, right: border };
const noBorder = { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' };
const noBorders = { top: noBorder, bottom: noBorder, left: noBorder, right: noBorder };

function table(header, rows, widths) {
  const total = widths.reduce((a, b) => a + b, 0);
  const mk = (cells, isHead) => new TableRow({
    tableHeader: isHead,
    children: cells.map((c, i) => new TableCell({
      borders, width: { size: widths[i], type: WidthType.DXA },
      shading: isHead ? { fill: BLUE, type: ShadingType.CLEAR, color: 'auto' } : undefined,
      margins: { top: 60, bottom: 60, left: 100, right: 100 },
      children: String(c).split('\n').map((l) => new Paragraph({
        spacing: { after: 40 },
        children: runs(l, isHead ? { bold: true, color: 'FFFFFF', size: 20 } : { size: 20 }),
      })),
    })),
  });
  const rs = [];
  if (header) rs.push(mk(header, true));
  rows.forEach((r) => rs.push(mk(r, false)));
  return new Table({ width: { size: total, type: WidthType.DXA }, columnWidths: widths, rows: rs });
}

function box(title, text, fill = SOFT, accent = ORANGE) {
  const side = { style: BorderStyle.SINGLE, size: 18, color: accent };
  return new Table({
    width: { size: TW, type: WidthType.DXA }, columnWidths: [TW],
    rows: [new TableRow({ children: [new TableCell({
      width: { size: TW, type: WidthType.DXA },
      borders: { ...noBorders, left: side },
      shading: { fill, type: ShadingType.CLEAR, color: 'auto' },
      margins: { top: 100, bottom: 100, left: 180, right: 180 },
      children: [
        new Paragraph({ spacing: { after: 60 }, children: [new TextRun({ text: strip(title), bold: true, color: accent, font: FONT })] }),
        ...text.split('\n').map((l) => new Paragraph({ spacing: { after: 60 }, children: runs(l, { size: 21 }) })),
      ],
    })] })],
  });
}
const gap = (n = 120) => new Paragraph({ spacing: { after: n }, children: [] });

function titleBlock(L, suffix) {
  return [
    new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: `PHRASAL VERBS · ${L.num.toUpperCase()}${suffix ? ' · ' + suffix.toUpperCase() : ''}`, font: FONT, size: 20, bold: true, color: ORANGE })] }),
    new Paragraph({ heading: HeadingLevel.TITLE, children: [new TextRun({ text: L.title, font: FONT })] }),
    new Paragraph({ spacing: { after: 240 }, border: { bottom: { style: BorderStyle.SINGLE, size: 8, color: BLUE, space: 6 } },
      children: [new TextRun({ text: L.subtitle, italics: true, color: GREY, font: FONT })] }),
  ];
}

// ---------------------------------------------------------------- lesson body
function introBody(L) {
  const out = [];
  L.sections.forEach((s) => {
    out.push(H(s.title, HeadingLevel.HEADING_1));
    s.blocks.forEach(([kind, ...rest]) => {
      if (kind === 'p') out.push(...lines(rest[0]));
      else if (kind === 'table') {
        const [head, rows] = rest;
        const w = head.length === 3 ? [2300, 3000, TW - 5300] : [TW / 2, TW / 2];
        out.push(table(head, rows, w), gap());
      } else if (kind === 'tip') out.push(box(rest[0], rest[1], LIGHT, BLUE), gap());
      else if (kind === 'examples') rest[0].forEach(([en, fr]) => out.push(new Paragraph({
        indent: { left: 360 }, spacing: { after: 60 },
        children: [...runs(en, { italics: true }), new TextRun({ text: '  →  ', color: GREY, font: FONT }), ...runs(fr, { color: GREY })],
      })));
      else if (kind === 'list') rest[0].forEach((it) => out.push(new Paragraph({ numbering: { reference: 'bullets', level: 0 }, spacing: { after: 80 }, children: runs(it) })));
    });
  });
  return out;
}

function getBody(L) {
  const out = [];
  out.push(new Paragraph({ spacing: { after: 60 }, children: [new TextRun({ text: 'Légende – type grammatical', bold: true, color: BLUE, font: FONT })] }));
  out.push(table(null, L.legend.map(([k, v]) => [`**${k}**`, v]), [700, TW - 700]), gap(200));
  L.verbs.forEach((v, i) => {
    out.push(new Paragraph({
      heading: HeadingLevel.HEADING_2,
      children: [new TextRun({ text: `${i + 1}. ${v.head.toUpperCase()}`, font: FONT }),
        new TextRun({ text: `    ${v.pattern}   [type ${v.type}]`, font: FONT, size: 19, bold: false, color: GREY, italics: true })],
    }));
    v.meanings.forEach((m, j) => {
      const ch = [new TextRun({ text: `${j + 1}. `, bold: true, color: ORANGE, font: FONT }), ...runs(m.tr, { bold: true })];
      if (m.tag) ch.push(new TextRun({ text: `  [${m.tag}]`, color: ORANGE, size: 19, font: FONT }));
      out.push(new Paragraph({ keepNext: true, spacing: { before: 60, after: 40 }, indent: { left: 200 }, children: ch }));
      m.ex.forEach(([en, fr]) => {
        out.push(new Paragraph({ keepNext: true, indent: { left: 560 }, spacing: { after: 0 }, children: runs(en, { italics: true }) }));
        out.push(new Paragraph({ indent: { left: 560 }, spacing: { after: 60 }, children: runs(fr, { color: GREY, size: 20 }) }));
      });
    });
    if (v.note) out.push(new Paragraph({ indent: { left: 200 }, spacing: { before: 60, after: 80 },
      children: [new TextRun({ text: 'À noter : ', bold: true, color: BLUE, font: FONT }), ...runs(v.note, { size: 21 })] }));
    if (v.also) out.push(new Paragraph({ indent: { left: 200 }, spacing: { before: 40, after: 80 },
      children: [new TextRun({ text: 'Mot dérivé : ', bold: true, color: BLUE, font: FONT }), ...runs(v.also, { size: 21 })] }));
  });
  out.push(H('À retenir', HeadingLevel.HEADING_1));
  L.boxes.forEach((b) => out.push(box(b.title, b.text), gap()));
  out.push(H('Pour aller plus loin : d\'autres phrasal verbs avec get', HeadingLevel.HEADING_1));
  out.push(table(['Phrasal verb', 'Sens', 'Exemple'], L.bonus.map(([a, b, c]) => [`**${a}**`, b, c]), [2100, 3400, TW - 5500]));
  return out;
}

// ---------------------------------------------------------------- exercises
const LET = 'abcdefghijklmnop';
const BLANK = '______________';

function exercisesStudent(L) {
  const out = [new Paragraph({ children: [new PageBreak()] }), H('Exercices', HeadingLevel.HEADING_1)];
  L.exercises.forEach((ex) => {
    out.push(H(`${ex.id}. ${ex.title}`, HeadingLevel.HEADING_2));
    out.push(P(ex.instr, {}, { italics: true, color: GREY }));
    if (ex.bank) out.push(box('Liste', ex.bank.join('   ·   '), LIGHT, BLUE), gap(80));
    if (ex.type === 'match') {
      const rows = ex.items.map((it, i) => [`**${i + 1}.** ${it.left}`, `**${LET[i]})** ${ex.items[ex.order[i]].right}`]);
      out.push(table(null, rows, [TW / 2, TW / 2]));
      out.push(P('Réponses :  ' + ex.items.map((_, i) => `${i + 1} – ___`).join('   '), { spacing: { before: 120, after: 120 } }));
      return;
    }
    ex.items.forEach((it, i) => {
      const num = new TextRun({ text: `${i + 1}.  `, bold: true, color: ORANGE, font: FONT });
      if (ex.type === 'mcq') {
        out.push(new Paragraph({ keepNext: true, spacing: { after: 20 }, children: [num, ...runs(it.q.replace(/____/g, BLANK))] }));
        out.push(new Paragraph({ indent: { left: 400 }, spacing: { after: 100 },
          children: runs(it.options.map((o, k) => `${LET[k]}) ${o}`).join('        '), { color: '404040' }) }));
      } else if (ex.type === 'gap') {
        out.push(new Paragraph({ spacing: { after: 140, line: 300 }, children: [num, ...runs(it.q.replace(/____/g, '_____________________'))] }));
      } else { // rewrite, translate
        out.push(new Paragraph({ keepNext: true, spacing: { after: 40 }, children: [num, ...runs(it.q)] }));
        out.push(new Paragraph({ indent: { left: 400 }, spacing: { after: 140 },
          children: [new TextRun({ text: '→ ' + '_'.repeat(62), color: 'A6A6A6', font: FONT })] }));
      }
    });
  });
  return out;
}

function exercisesKey(L) {
  const out = [];
  L.exercises.forEach((ex) => {
    out.push(H(`${ex.id}. ${ex.title}`, HeadingLevel.HEADING_2));
    if (ex.type === 'match') {
      const inv = {}; ex.order.forEach((src, pos) => { inv[src] = pos; });
      out.push(P(ex.items.map((it, i) => `**${i + 1} – ${LET[inv[i]]}**`).join('    ')));
      ex.items.forEach((it, i) => out.push(P(`${i + 1}. ${it.left} → ${it.right}`, { indent: { left: 300 }, spacing: { after: 40 } }, { size: 20 })));
      return;
    }
    ex.items.forEach((it, i) => {
      let t;
      if (ex.type === 'mcq') {
        const ans = it.options[it.a];
        t = it.q.includes('____') ? it.q.replace('____', `**${ans}**`) + `   (${LET[it.a]})` : `${it.q}  →  **${ans}**`;
      } else if (ex.type === 'gap') {
        t = it.q.replace('____', `**${it.a.join(' / ')}**`);
      } else {
        t = `${it.q}  →  **${it.a[0]}**` + (it.a.length > 1 ? `  (ou : ${it.a.slice(1).join(' / ')})` : '');
      }
      out.push(new Paragraph({ spacing: { after: 80 }, children: [new TextRun({ text: `${i + 1}.  `, bold: true, color: ORANGE, font: FONT }), ...runs(t)] }));
    });
  });
  return out;
}

// ---------------------------------------------------------------- document
function doc(children, footerText) {
  return new Document({
    creator: 'F-X Priour',
    styles: {
      default: { document: { run: { font: FONT, size: 22 } } },
      paragraphStyles: [
        { id: 'Title', name: 'Title', basedOn: 'Normal', next: 'Normal', run: { font: FONT, size: 48, bold: true, color: BLUE }, paragraph: { spacing: { before: 0, after: 60 }, keepNext: true } },
        { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: FONT, size: 30, bold: true, color: BLUE }, paragraph: { spacing: { before: 300, after: 120 }, keepNext: true, outlineLevel: 0 } },
        { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: FONT, size: 25, bold: true, color: BLUE }, paragraph: { spacing: { before: 260, after: 80 }, keepNext: true, outlineLevel: 1,
          border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: 'BFBFBF', space: 2 } } } },
      ],
    },
    numbering: { config: [{ reference: 'bullets', levels: [{ level: 0, format: LevelFormat.BULLET, text: '•', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 500, hanging: 280 } } } }] }] },
    sections: [{
      properties: { page: { size: { width: PAGE_W, height: 16838 }, margin: { top: MARGIN, bottom: MARGIN, left: MARGIN, right: MARGIN } } },
      footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.RIGHT, children: [
        new TextRun({ text: footerText + '   ·   ', size: 17, color: GREY, font: FONT }),
        new TextRun({ children: [PageNumber.CURRENT], size: 17, color: GREY, font: FONT })] })] }) },
      children,
    }],
  });
}

(async () => {
  for (const L of lessons) {
    const short = L.id === '00-intro' ? 'intro' : L.id.split('-')[1];
    const body = L.id === '00-intro' ? introBody(L) : getBody(L);
    const lead = L.lead.map((t) => P(t));
    const student = doc([...titleBlock(L), ...lead, ...body, ...exercisesStudent(L)], `Phrasal verbs – ${L.num}`);
    const key = doc([...titleBlock(L, 'Corrigé'), ...exercisesKey(L)], `Phrasal verbs – ${L.num} – corrigé`);
    const base = `PV_${L.id.slice(0, 2)}_${short}`;
    fs.writeFileSync(`${OUT}/${base}.docx`, await Packer.toBuffer(student));
    fs.writeFileSync(`${OUT}/${base}_corrige.docx`, await Packer.toBuffer(key));
    console.log('wrote', base);
  }
})();

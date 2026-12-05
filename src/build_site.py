# -*- coding: utf-8 -*-
"""Generate the GitHub Pages site (index + one page per lesson) from content.py."""
import html, json, os, re, sys
import content as C

OUT = sys.argv[1] if len(sys.argv) > 1 else "site"
os.makedirs(f"{OUT}/assets", exist_ok=True)


def md(s):
    """**bold** / *italic* -> <strong>/<em>, text escaped; \n -> <br>."""
    s = html.escape(s, quote=False)
    out, b, i, k = [], False, False, 0
    while k < len(s):
        if s.startswith("**", k):
            out.append("</strong>" if b else "<strong>"); b = not b; k += 2
        elif s[k] == "*":
            out.append("</em>" if i else "<em>"); i = not i; k += 1
        else:
            out.append(s[k]); k += 1
    return "".join(out).replace("\n", "<br>")


def page(title, body, extra_head="", data=None):
    data_js = f"<script>window.EXERCISES = {json.dumps(data, ensure_ascii=False)};</script>\n<script src=\"assets/exercises.js\"></script>" if data else ""
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,600;8..60,700&family=Source+Sans+3:ital,wght@0,400;0,600;0,700;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
{extra_head}
</head>
<body>
{body}
<footer class="site-footer"><a href="index.html">← Toutes les leçons</a> · Phrasal verbs – F-X Priour</footer>
{data_js}
</body>
</html>
"""


def header(L, pdf):
    lead = "".join(f"<p>{md(p)}</p>" for p in L["lead"])
    return f"""<header class="hero">
  <div class="wrap">
    <a class="crumb" href="index.html">Phrasal verbs</a>
    <p class="kicker">{html.escape(L['num'])}</p>
    <h1>{html.escape(L['title'])}</h1>
    <p class="subtitle">{html.escape(L['subtitle'])}</p>
  </div>
</header>
<main class="wrap">
<section class="lead">{lead}
  <p class="actions"><a class="btn ghost" href="pdf/{pdf}" download>Télécharger la fiche (PDF)</a>
  <a class="btn ghost" href="#exercices">Aller aux exercices ↓</a>
  <button class="btn ghost" id="toggle-fr" type="button">Masquer les traductions</button></p>
</section>
"""


def table(head, rows):
    h = "".join(f"<th>{md(c)}</th>" for c in head) if head else ""
    r = "".join("<tr>" + "".join(f"<td>{md(str(c))}</td>" for c in row) + "</tr>" for row in rows)
    return f'<div class="table-wrap"><table>{"<thead><tr>" + h + "</tr></thead>" if h else ""}<tbody>{r}</tbody></table></div>'


def intro_body(L):
    out = []
    for s in L["sections"]:
        out.append(f'<section class="block"><h2>{md(s["title"])}</h2>')
        for b in s["blocks"]:
            kind = b[0]
            if kind == "p":
                out.append(f"<p>{md(b[1])}</p>")
            elif kind == "table":
                out.append(table(b[1], b[2]))
            elif kind == "tip":
                out.append(f'<aside class="tip"><h3>{md(b[1])}</h3><p>{md(b[2])}</p></aside>')
            elif kind == "examples":
                out.append('<ul class="examples">' + "".join(f'<li><span class="en">{md(en)}</span> <span class="fr">{md(fr)}</span></li>' for en, fr in b[1]) + "</ul>")
            elif kind == "list":
                out.append("<ul class=\"tips\">" + "".join(f"<li>{md(x)}</li>" for x in b[1]) + "</ul>")
        out.append("</section>")
    return "\n".join(out)


def get_body(L):
    out = ['<section class="block"><h2>Légende – type grammatical</h2><div class="legend">']
    out += [f'<div><b>{k}</b><span>{md(v)}</span></div>' for k, v in L["legend"]]
    out.append("</div>")
    out.append('<nav class="verb-nav">' + "".join(
        f'<a href="#v{i+1}">{html.escape(v["head"])}</a>' for i, v in enumerate(L["verbs"])) + "</nav></section>")
    for i, v in enumerate(L["verbs"]):
        out.append(f'<section class="verb" id="v{i+1}"><div class="verb-head"><span class="num">{i+1}</span>'
                   f'<h2>{html.escape(v["head"].upper())}</h2><span class="type">type {html.escape(v["type"])}</span></div>'
                   f'<p class="pattern">{html.escape(v["pattern"])}</p><ol class="meanings">')
        for m in v["meanings"]:
            tag = f' <span class="tag">{html.escape(m["tag"])}</span>' if m.get("tag") else ""
            exs = "".join(f'<li><span class="en">{md(en)}</span><span class="fr">{md(fr)}</span></li>' for en, fr in m["ex"])
            out.append(f'<li><p class="tr">{md(m["tr"])}{tag}</p><ul class="examples">{exs}</ul></li>')
        out.append("</ol>")
        if v.get("note"):
            out.append(f'<p class="note"><b>À noter :</b> {md(v["note"])}</p>')
        if v.get("also"):
            out.append(f'<p class="note"><b>Mot dérivé :</b> {md(v["also"])}</p>')
        out.append("</section>")
    out.append('<section class="block"><h2>À retenir</h2>')
    for b in L["boxes"]:
        out.append(f'<aside class="tip warm"><h3>{md(b["title"])}</h3><p>{md(b["text"])}</p></aside>')
    out.append("</section>")
    out.append('<section class="block"><h2>Pour aller plus loin : d\'autres phrasal verbs avec get</h2>')
    out.append(table(["Phrasal verb", "Sens", "Exemple"], [[f"**{a}**", b, c] for a, b, c in L["bonus"]]))
    out.append("</section>")
    return "\n".join(out)


def exercises_html(L):
    return """<section class="block" id="exercices"><h2>Exercices</h2>
<p class="muted">Les exercices se corrigent automatiquement. Cliquez sur « Vérifier » à la fin de chaque exercice ; « Solutions » affiche les bonnes réponses.</p>
<div id="ex-root"></div>
<div class="total" id="total"></div>
</section>
</main>"""


def ex_data(L):
    data = []
    for ex in L["exercises"]:
        d = dict(ex)
        d["title_html"] = md(f'{ex["id"]}. {ex["title"]}')
        d["instr_html"] = md(ex["instr"])
        items = []
        for it in ex["items"]:
            it = dict(it)
            for k in ("q", "left", "right"):
                if k in it:
                    it[k + "_html"] = md(it[k])
            items.append(it)
        d["items"] = items
        data.append(d)
    return data


pdf_names = {"00-intro": "PV_00_intro.pdf", "01-get": "PV_01_get.pdf"}
for L in C.LESSONS:
    body = header(L, pdf_names[L["id"]]) + (intro_body(L) if L["id"] == "00-intro" else get_body(L)) + exercises_html(L)
    with open(f"{OUT}/{L['id']}.html", "w", encoding="utf-8") as f:
        f.write(page(f"{L['num']} – {L['title']}", body, data=ex_data(L)))

# ---------------------------------------------------------------- index
cards = []
for L in C.LESSONS:
    cards.append(f'<a class="card" href="{L["id"]}.html"><span class="kicker">{html.escape(L["num"])}</span>'
                 f'<h2>{html.escape(L["title"])}</h2><p>{html.escape(L["subtitle"])}</p></a>')
for n, (verb, sub) in enumerate([("LOOK", "look after, look up, look forward to…"), ("PUT", "put off, put up with, put on…")], start=2):
    cards.append(f'<div class="card soon"><span class="kicker">Leçon {n} · bientôt</span><h2>Phrasal verbs with {verb}</h2><p>{sub}</p></div>')
index_body = f"""<header class="hero">
  <div class="wrap">
    <p class="kicker">Anglais · niveau B1–B2</p>
    <h1>Puzzling phrasal verbs</h1>
    <p class="subtitle">Les verbes à particule les plus fréquents, un verbe à la fois – explications en français, exemples traduits, exercices autocorrigés.</p>
  </div>
</header>
<main class="wrap"><div class="cards">{''.join(cards)}</div>
<p class="muted center">Conseil : commencez par la leçon 0, qui explique comment fonctionnent tous les phrasal verbs.</p></main>"""
with open(f"{OUT}/index.html", "w", encoding="utf-8") as f:
    f.write(page("Puzzling phrasal verbs", index_body))
print("site built in", OUT)

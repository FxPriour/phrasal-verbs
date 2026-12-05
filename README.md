# Puzzling phrasal verbs

Leçons d'anglais (niveau B1–B2) sur les phrasal verbs les plus fréquents, un verbe à la fois – explications en français, exemples traduits et exercices autocorrigés.

**Site :** https://fxpriour.github.io/phrasal-verbs/

| Leçon | Page | Fiche PDF |
|---|---|---|
| 0 – Phrasal verbs : mode d'emploi | [00-intro.html](00-intro.html) | [PDF](pdf/PV_00_intro.pdf) |
| 1 – Phrasal verbs with GET (19 verbes) | [01-get.html](01-get.html) | [PDF](pdf/PV_01_get.pdf) |
| 2 – LOOK | à venir | |
| 3 – PUT | à venir | |

## Organisation

- `index.html`, `00-intro.html`, `01-get.html` – pages générées (HTML/CSS/JS sans dépendance).
- `assets/` – feuille de style et moteur d'exercices (QCM, textes à trous, appariement, réécriture, traduction).
- `pdf/` – fiches élèves.
- `src/` – source unique du contenu (`content.py`) et scripts de génération des pages, des fiches Word/PDF, des diaporamas et des listes Quizlet. Pour ajouter une leçon, compléter `content.py` puis relancer `make_all.sh`.

© F-X Priour

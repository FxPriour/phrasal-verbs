#!/bin/bash
# Rebuild every output: docx/pdf/pptx/Quizlet into dist/docs, website into dist/site
set -e
cd "$(dirname "$0")"
SK=/root/.claude/skills/synced/0b3b6990-b66a-46a5-83f7-e9a9f604bb7d_d0cce74f-cb33-4c82-b2bf-f1c507bb8293
D=dist/docs; S=dist/site
mkdir -p $D $S/assets $S/pdf $S/src $D/tmp_pptx
python3 -c "import json, content as c; json.dump(c.LESSONS, open('lessons.json','w'), ensure_ascii=False, indent=1)"
node build_docx.js $D
for f in $D/*.docx; do zip -d "$f" '*/' >/dev/null 2>&1 || true; done
(cd $D && python3 $SK/docx/scripts/office/soffice.py --headless --convert-to pdf *.docx >/dev/null 2>&1)
node build_pptx.js $D
python3 - <<'EOF'
import content as c
for L in c.LESSONS:
    short = L["id"].replace("-", "_")
    for i, s in enumerate(L["quizlet"], 1):
        name = f"dist/docs/Quizlet_PV_{short}_{i}.txt" if len(L["quizlet"]) > 1 else f"dist/docs/Quizlet_PV_{short}.txt"
        with open(name, "w", encoding="utf-8") as f:
            f.write("\n".join(f"{a}\t{b}" for a, b in s["cards"]) + "\n")
EOF
python3 build_site.py $S
cp site_assets/* $S/assets/
cp $D/PV_00_intro.pdf $D/PV_01_get.pdf $S/pdf/
cp content.py build_docx.js build_pptx.js build_site.py make_all.sh $S/src/
cp -r site_assets $S/src/
rmdir $D/tmp_pptx
ls -la $D $S

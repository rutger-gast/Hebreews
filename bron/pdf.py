import json,sys,re,html
s=open('out.html',encoding='utf-8').read()
data=json.loads(re.search(r'const CHAPTERS = (\[.*?\]);\n',s,re.S).group(1))
words=data[0]['words']
rows=[]
for les in range(1,11):
    ws=[w for w in words if w[4]==les]
    rows.append(f'<h2>Les {les}</h2><table><tr><th>Nederlands</th><th class="h">Hebreeuws</th><th>Transcriptie</th></tr>'+''.join(
        f'<tr><td>{html.escape(w[0])}</td><td class="he" dir="rtl">{w[1]}</td><td>{w[2]}</td></tr>' for w in ws)+'</table>')
doc=f'''<!DOCTYPE html><html lang="nl"><head><meta charset="utf-8"><title>Woordenlijst H1 per les</title><style>
body{{font-family:"DejaVu Sans",sans-serif;font-size:10.5pt;color:#1d2433;margin:0}}
h1{{font-size:17pt;margin:0 0 2px}} .sub{{color:#6b7385;font-size:9pt;margin-bottom:10px}}
.box{{background:#f6f1e7;border-left:4px solid #c8962e;padding:8px 10px;font-size:8.5pt;margin-bottom:10px}}
h2{{font-size:12pt;margin:14px 0 4px;break-after:avoid}} table{{width:100%;border-collapse:collapse;break-inside:avoid}}
th{{text-align:left;font-size:8pt;text-transform:uppercase;color:#6b7385;border-bottom:1.5px solid #1d2433;padding:3px 6px}} th.h{{text-align:right}}
td{{border-bottom:1px solid #e4dccb;padding:3px 6px;vertical-align:middle}} td.he{{font-family:"Noto Serif Hebrew","Noto Sans Hebrew","DejaVu Sans",serif;font-size:17pt;text-align:right;width:28%}}
td b{{color:#1f3a5f}} td u{{text-underline-offset:2px}}</style></head><body>
<h1>Woordenlijst Bijbels Hebreeuws 1: per les, met transcriptie</h1>
<div class="sub">Woordenlijst: Digitaal Hebreeuws, Luce/CRC (Tilburg). Volgorde en vocalisatie zoals in de lijst per les; transcriptie toegevoegd volgens de regels van Luce.</div>
<div class="box"><b>Transcriptie volgens de regels van Luce/CRC.</b> De lettergreep met de klemtoon staat <b>vet</b>. <b>’</b> = א, <b>‘</b> = ע (niet uitgesproken) · <b>q</b> = ק · <b>š</b> = שׁ (sj) · <b>s</b> = ס/שׂ · <b>ts</b> = צ · <b>ch</b> = ח · <b>j</b> = י · <b>w</b> = ו. <b>b, k, p</b> = ב, כ, פ met dagesj; onderstreept (<u>b</u>, <u>k</u>, <u>p</u>) = zonder dagesj, uitgesproken als v, ch, f. Een verdubbelde medeklinker geeft een dagesj forte aan. Een kleine letter boven de regel (<b>ᵉ</b>, <b>ᵃ</b>) is een vervluchtigde klinker (sjwa mobile, chatef).</div>
{''.join(rows)}</body></html>'''
open('/tmp/lijst.html','w',encoding='utf-8').write(doc)

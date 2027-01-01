"""Render analyst-prepared data. No networking or external assets."""
import json,sys
from html import escape
from urllib.parse import urlsplit
from pathlib import Path

def cell(value):
    s=str(value)
    text=escape(s)
    if s.startswith(('https://','http://')) and not any(c.isspace() for c in s):
        try:
            u=urlsplit(s)
            if u.hostname and not u.username and not u.password:
                return f'<a href="{text}" rel="noreferrer">{text}</a>'
        except ValueError:
            pass
    return text

def render(d):
    if not all(d.get(k) for k in ('title','date','decision','sections')):
        raise ValueError('Missing report headline, date, decision or sections')
    title=escape(d['title'])
    out=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>'''+title+'''</title><style>
*{box-sizing:border-box}body{max-width:1100px;margin:auto;padding:4%;font:16px/1.5 system-ui;color:#172f43}header{background:#11354a;color:white;border-top:7px solid #4ad7ae;padding:4%;border-radius:10px}small{letter-spacing:1px;color:#a5f1df}h1{line-height:1.1}h2{margin:2em 0 .6em;font-size:1.25rem;color:#086458}section{overflow:auto}table{width:100%;border-collapse:collapse;table-layout:fixed}th,td{padding:12px;text-align:left;vertical-align:top;overflow-wrap:anywhere;border-bottom:1px solid #dce5ec}th{background:#d9eeeb}td:first-child{font-weight:600}tr:nth-child(even){background:#f5f8fa}a{color:#086458}footer{margin:2em 0;color:#516579}
@media screen and (max-width:670px){table{min-width:640px}body{font-size:15px}}
@media print{body{font-size:10pt;padding:0}section{overflow:visible}header,small{color:#143244;background:white}tr{break-inside:avoid}h2{break-after:avoid}td,th{padding:5pt}}
</style><body><header><small>MARKET INTELLIGENCE / '''+escape(d['date'])+'</small><h1>'+title+'</h1><p>'+escape(d['decision'])+'</p></header>']
    for sec in d['sections']:
        cols=sec['columns']
        if not cols or not sec['rows']: raise ValueError('Empty table')
        out.append('<h2>'+escape(sec['title'])+'</h2><section><table><thead><tr>'+''.join('<th scope="col">'+escape(x)+'</th>' for x in cols)+'</tr></thead><tbody>')
        for row in sec['rows']:
            if len(row)!=len(cols): raise ValueError('Column count mismatch')
            out.append('<tr>'+''.join('<td>'+cell(x)+'</td>' for x in row)+'</tr>')
        out.append('</tbody></table></section>')
    return ''.join(out)+'<footer>Point-in-time review. Recheck terms before quoting.</footer></body></html>'
if __name__=='__main__':
    result=render(json.loads(Path(sys.argv[1]).read_text(encoding='utf-8')))
    with open(sys.argv[2],'x',encoding='utf-8') as f:f.write(result)

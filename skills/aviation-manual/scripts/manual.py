"""Search: python manual.py search 氧气 --doc FCOM --limit 8
Read: python manual.py page FCOM 434 --part 6
Screenshot: python manual.py page FCOM 434 --part 6 --png out.png
Verify backup: python manual.py verify
"""
from pathlib import Path
import argparse,json,sqlite3,hashlib,os
root=Path(os.environ.get('FLIGHT_LIBRARY_ROOT', '/workspace/flight-library')).expanduser().resolve()
if not (root/'catalog.json').is_file():
 raise SystemExit('未找到资料库。请设置 FLIGHT_LIBRARY_ROOT 为包含 catalog.json 与 pages.sqlite3 的目录。')
p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='cmd',required=True)
a=s.add_parser('search');a.add_argument('query');a.add_argument('--doc');a.add_argument('--limit',type=int,default=10)
a=s.add_parser('page');a.add_argument('doc');a.add_argument('page',type=int);a.add_argument('--part',type=int);a.add_argument('--png')
s.add_parser('verify');args=p.parse_args();catalog=json.loads((root/'catalog.json').read_text())
if args.cmd=='verify':
 for r in catalog:
  assert hashlib.sha256((root/r['pdf']).read_bytes()).hexdigest()==r['sha256'],r['pdf']
 print(f'OK: {len(catalog)} PDFs verified');raise SystemExit
con=sqlite3.connect(root/'pages.sqlite3');con.row_factory=sqlite3.Row
if args.cmd=='search':
 terms=args.query.split();sql='SELECT * FROM pages WHERE '+' AND '.join('text LIKE ?' for _ in terms);values=['%'+x+'%' for x in terms]
 if args.doc:sql+=' AND doc_id=?';values.append(args.doc)
 sql+=' LIMIT ?';values.append(args.limit)
 for row in con.execute(sql,values):
  r=dict(row);t=r.pop('text');at=t.lower().find(terms[0].lower());r['excerpt']=t[max(0,at-100):at+650];print(json.dumps(r,ensure_ascii=False))
else:
 r=next((r for r in catalog if r['doc_id']==args.doc and r['part']==args.part),None)
 if not r:raise SystemExit('Specify valid document and FCOM --part number; see catalog.json')
 row=con.execute('SELECT * FROM pages WHERE doc_id=? AND part IS ? AND pdf_page=?',(args.doc,args.part,args.page)).fetchone()
 if not row:raise SystemExit('Page not found')
 print(dict(row)['text'])
 if args.png:
  import fitz
  d=fitz.open(root/r['pdf']);d[args.page-1].get_pixmap(matrix=fitz.Matrix(2,2)).save(args.png);print('Saved',args.png)

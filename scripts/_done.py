import json,sys
# usage: _done.py id 'json list of [id,label,summary]' 'json related'
i=sys.argv[1];new=json.loads(sys.argv[2]);rel=json.loads(sys.argv[3]) if len(sys.argv)>3 else None
p='data/graph.json';g=json.load(open(p));N={n['id']:n for n in g['nodes']}
n=N[i];n['status']='done';n['done']='2026-12-06'
if rel:n['related']=[r for r in rel if r in N]
for nid,label,sm in new:
    if nid in N: continue
    x={'id':nid,'label':label,'parent':i,'domain':n['domain'],'status':'planned','priority':4,'summary':sm,'added':'2026-12-06','related':[]}
    g['nodes'].append(x);N[nid]=x
    open('changelog/2026-12-06.md','a').write(f"- [new] {label} ({nid}) ← {n['label']}\n")
g['updated']='2026-12-06'
open('changelog/2026-12-06.md','a').write(f"- [done] {n['label']} ({i})\n")
json.dump(g,open(p,'w'),ensure_ascii=False,indent=1)

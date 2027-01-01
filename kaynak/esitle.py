"""python3 kaynak/esitle.py TARIH dosya...
claude-artifacts db_list (as_file) çıktılarından texts, drills, links belgelerini ek/dersler.json'a işler.
Dosya adı yerine texts=yol, drills=yol, links=yol yazılır. Bozuk belge alınmaz; olan silinmez, aynı id yenilenir."""
import json,os,re,sys
Y=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'ek','dersler.json')
D=json.load(open(Y,encoding='utf-8')) if os.path.exists(Y) else {}
LV=('A2','B1','B2','C1');AR=re.compile('[\u0600-\u06ff]');hata=0
def bak(t,o):
    if t=='links':assert o['l'] in LV and o['u'].startswith('https://') and o['t'] and o['n'];return
    x=json.loads(o['j']);assert re.fullmatch('[a-z0-9]+',o['id']) and x['l'] in LV
    if t=='texts':
        assert x['a'] and x['n'] and x['k'] and x['e']['f'] and isinstance(x['r'],list)
        assert all(s[1] and all('|' in p for p in s[0]) for s in x['s']) and len(x['s'])>3
        for q in x['q']:assert len(q[1])>3 and len(set(q[1]))==len(q[1]) and q[2],q[0]
    elif x['t']=='ceviri':assert all(v[0] and AR.search(v[1]) for v in x['i'])
    elif x['t']=='konusma':assert x['n'] and all(s[0] in 'ab' and s[1] and s[2] for s in x['s'])
    else:raise AssertionError('tür '+x['t'])
assert re.fullmatch(r'\d{4}-\d\d-\d\d',sys.argv[1])
for a in sys.argv[2:]:
    t,y=a.split('=',1);assert t in('texts','drills','links')
    m={o['id']:o for o in D.get(t,[])}
    for l in open(y,encoding='utf-8'):
        if not l.lstrip().startswith('{'):continue
        d=json.loads(l)
        if 'data' not in d:continue
        o={'id':d['id'],**{k:d['data'][k] for k in('d','j','l','t','a','u','n','o','w','v') if k in d['data']}}
        try:bak(t,o);m[o['id']]=o
        except Exception as e:hata=1;print('ALINMADI',t,d['id'],repr(e)[:200])
    D[t]=sorted(m.values(),key=lambda o:(o.get('d',''),o['id']))
D['tarih']=sys.argv[1];os.makedirs(os.path.dirname(Y),exist_ok=True)
json.dump(D,open(Y,'w',encoding='utf-8'),ensure_ascii=False,indent=1);print({k:len(v) for k,v in D.items() if k!='tarih'},D['tarih']);sys.exit(hata)

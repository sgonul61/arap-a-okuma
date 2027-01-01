"""python3 kaynak/dene.py : uygulamayı telefon boyutunda açar, bütün sayfaları gezer. Son satır TAMAM değilse yayımlamayın."""
import os,re,sys,threading,http.server,functools,json
from playwright.sync_api import sync_playwright
O=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=O));threading.Thread(target=sv.serve_forever,daemon=True).start()
U=f'http://localhost:{sv.server_port}/';bad=[]
with sync_playwright() as p:
    x=next((c for c in('/usr/bin/google-chrome','/usr/bin/chromium') if os.path.exists(c)),None)
    b=p.chromium.launch(executable_path=x) if x else p.chromium.launch();c=b.new_context(viewport={'width':360,'height':740});g=c.new_page();g.on('pageerror',lambda e:bad.append(str(e)))
    g.goto(U,wait_until='domcontentloaded');g.wait_for_timeout(2500)
    n=json.load(open(O+'/ek/dersler.json',encoding='utf-8'));html=g.inner_html('main')
    g.evaluate("document.querySelector('[data-lv=hepsi]').click()");g.wait_for_timeout(200)
    ids=g.evaluate("[...new Set([...document.querySelectorAll('.it[data-go]')].map(b=>b.dataset.go))]")
    for t in n['texts']:
        if 't-'+t['id'] not in ids:bad.append('ders görünmüyor: '+t['id'])
    g.evaluate("location.hash='dil'");g.wait_for_timeout(150);gl=g.evaluate("[...document.querySelectorAll('.gl[data-go^=dil-]')].map(b=>b.dataset.go)")
    g.evaluate("location.hash='konus'");g.wait_for_timeout(150);ks=g.evaluate("[...document.querySelectorAll('[data-go^=k-]')].map(b=>b.dataset.go)")
    g.evaluate("location.hash='kaynaklar'");g.wait_for_timeout(150);bl=[]
    for l in('A2','B1','B2','C1'):g.click(f'[data-lv={l}]');g.wait_for_timeout(80);bl+=g.evaluate("[...document.querySelectorAll('[data-go^=b-]')].map(b=>b.dataset.go)")
    if len(set(bl))<20:bad.append('bağlantı eksik '+str(len(set(bl))))
    P=['oku','tekrar','kaynaklar','istek','ceviri','soz','dakika','seviye','harekele']+gl+ks+[f'{i}/{s}' for i in ids for s in range(5)]+['metin']+bl
    for h in P:
        g.evaluate('h=>{location.hash=h}',h);g.wait_for_timeout(50)
        if len(g.inner_text('main'))<30:bad.append('boş: '+h)
        if g.evaluate('document.documentElement.scrollWidth')>360:bad.append('taşma: '+h)
    sv.shutdown();sv.server_close();g.evaluate("location.hash='oku'");g.reload(wait_until='domcontentloaded');g.wait_for_timeout(700)
    if not g.locator('.it').count():bad.append('internetsiz açılmadı')
    if n['texts'] and not g.evaluate('self.YENI'):bad.append('internetsiz ek dersler gelmedi')
    if len(sys.argv)>1:g.screenshot(path=sys.argv[1],full_page=True)
    b.close()
print(len(P),'sayfa,',len(ids),'ders');print('\n'.join(bad) or 'TAMAM');sys.exit(bool(bad))

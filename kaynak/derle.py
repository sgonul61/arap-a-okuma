"""python3 kaynak/derle.py [claude.html]
Telefon uygulamasını (../index.html, sw.js, manifest) kurar. Ad verilirse Claude sayfasının index.html'ini oraya yazar."""
import os,sys,json,hashlib
K=os.path.dirname(os.path.abspath(__file__));O=os.path.dirname(K)
R=lambda f:open(os.path.join(K,f),encoding='utf-8').read()
nav=lambda go,ico,t,x='':f'<button data-go="{go}"><svg class="i" viewBox="0 0 24 24" aria-hidden="true">{ico}</svg>{t}{x}</button>'
h='''<!DOCTYPE html>
<html lang="tr" translate="no"><head><meta charset="utf-8"><meta name="google" content="notranslate"><title>Seviyeli Arapça okuma</title>
<meta name="claude:search" content="Türkçe konuşanlar için A2–C1 Arapça ders programı. Her ders beş adımdır: hazırlık, harekesiz metin, kelimeler ve ifadeler, numaralı alıştırmalar, yüzdeli sınav. Kelimeye dokununca hareke, Türkçe anlam ve i‘râb notu açılır. Türkçeden Arapçaya çeviri, karşılıklı konuşma ve serbest konuşma alıştırmaları. Eşleştirme, sütunlara yerleştirme, doğru-yanlış, boşluk doldurma, cümle kurma, harekeleme ve yazma alıştırmaları; seviye testi, dil bilgisi konuları, öğretmene soru sorma, tekrar kartları, âyet ve hadis örnekleri, haber ve çizgi film bağlantıları. Graded Arabic reader and lessons.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Readex+Pro:wght@300..700&family=Noto+Kufi+Arabic:wght@600;700&family=Noto+Naskh+Arabic:wght@500;700&display=swap">
<style>
'''+R('style.css')+'''body:not(.tts) .au,body:not(.ask) .ak{display:none!important}
</style></head><body>
<header class="top"><div class="w"><button class="rnd" id="back" data-go="oku" aria-label="Geri" hidden><svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 12H4M10 6l-6 6 6 6"/></svg></button><span class="kf" id="mk0" lang="ar" aria-hidden="true">اقرأ</span><h1 id="hd">Seviyeli Arapça okuma</h1><button id="ogb" class="ak" data-ogr><svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5h16v11H9l-5 4zM9 9.500h6M9 12.500h4"/></svg>Öğretmen</button></div><div id="pg"></div></header>
<main id="m"></main>
<nav class="bot" id="nv" aria-label="Bölümler"><div class="w">'''+nav('oku','<path d="M4 11l8-7 8 7v9h-5v-6H9v6H4z"/>','Dersler')+nav('tekrar','<path d="M20 11a8 8 0 1 0-2 6M20 4v7h-7"/>','Kelimeler','<span id="due"></span>')+nav('dil','<path d="M5 4h14v16H5zM9 8h6M9 12h6M9 16h3"/>','Dil bilgisi')+nav('kaynaklar','<path d="M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM15.500 8.500l-2 5-5 2 2-5z"/>','Keşfet')+nav('istek','<path d="M4 20l1-4L16 5l3 3L8 19zM14 7l3 3"/>','İstek')+'''</div></nav>
<div id="ov" data-shut hidden></div>
<div id="og" role="dialog" aria-label="Öğretmen" hidden><div class="w"><div class="eh"><h2>Öğretmen</h2><button data-shut>Kapat</button></div><div id="ob"></div></div></div>
<aside id="pan" hidden aria-live="polite"><div class="w"></div></aside>
<script>
{
'''
h=(h+R('data.js')+R('extra.js')+R('gramer.js')+R('links.js')+R('tercume.js')+R('app.js')+'}\n</script></body></html>\n')

if len(sys.argv)>1:open(sys.argv[1],'w',encoding='utf-8').write(h)
def r(a,b,n=1):
    global h
    assert h.count(a)>=1,a;h=h.replace(a,b)
shim="""<script>
// Ek dersler ek/dersler.json dosyasından gelir; bağlantı yoksa son indirilen kullanılır
{const P=fetch("ek/dersler.json",{cache:"no-cache"}).then(r=>r.json()).then(d=>{self.YENI=d.tarih;return d}).catch(()=>({}));
self.claude={use:async n=>n=="db"?{collection:n=>({get:async()=>({docs:((await P)[n]||[]).map(o=>({id:o.id,data:()=>o}))})})}:null};
const D="sgonul61/arap-a-okuma";
self.ISTEKYOL=t=>"https://github.com/"+D+"/issues/new?title="+encodeURIComponent("İstek: "+t.slice(0,60))+"&body="+encodeURIComponent(t);
self.ISTEK=f=>fetch("https://api.github.com/repos/"+D+"/issues?state=all&creator=sgonul61&per_page=30").then(r=>r.json()).then(l=>f((Array.isArray(l)?l:[]).filter(i=>!i.pull_request).map(i=>({text:i.body||i.title,status:i.state=="open"?"bekliyor":i.state_reason=="not_planned"?"yapılmadı":"yapıldı",at:+new Date(i.created_at)})))).catch(()=>f([]))}
</script>
"""
r('<header class="top">',shim+'<header class="top">')
r('&display=swap">','&display=swap" media="print" onload="this.media=\'all\'">')
r('sdb=db;','if(self.ISTEK)self.ISTEK(q=>{wl=q;wlist()});')
r('db.collection("wishes").get().then(q=>{wl=q.docs.map(d=>d.data()).sort((a,b)=>b.at-a.at);wlist()}).catch(()=>{});','')
r('Öğretmen bu görünümde açık değil. Programı Claude uygulamasında açın; sorunuzu sohbette de sorabilirsiniz.','Öğretmen bu uygulamada yok. Programı Claude uygulamasında açtığınızda sorabilirsiniz.')
r('Serbest konuşma bu görünümde açık değil. Programı Claude uygulamasında açın; bu arada hazır konuşmalarla çalışabilirsiniz.','Serbest konuşma bu uygulamada yok. Programı Claude uygulamasında açtığınızda çalışır; burada hazır konuşmaları yapabilirsiniz.')
r('if(!sdb){$("#wm").textContent="Şu an kaydedilemiyor. Yazınız burada duruyor; isteği sohbette de söyleyebilirsiniz.";return}','if(self.ISTEKYOL){open(self.ISTEKYOL(v),"_blank");$("#wm").textContent="GitHub sayfası açıldı. Orada yeşil Create düğmesine basınca istek gönderilir.";return}')
r('İstekler, yeni metin eklenen günlerde okunur ve sonucu burada yazılır.','İstek GitHub’da açılır ve herkes görebilir; özel bilgi yazmayın. Her akşam okunur, sonucu burada görünür.')
r('İsteği kaydet','İsteği gönder')
r('Söylediğiniz yazıya dökülür, doğrusuyla karşılaştırılır ve yanlışınızı öğretmen düzeltir.','Söylediğiniz yazıya dökülür ve doğrusuyla karşılaştırılır.')
r('Üstteki Öğretmen düğmesinden sorabilirsiniz.','Başka bir sözle arayın.')
r('Claude uygulamasının içindeyseniz bu sayfanın bağlantısını Chrome’da açın ya da aşağıdaki','Olmazsa aşağıdaki')
r('<title>','<meta name="robots" content="noindex"><meta name="theme-color" content="#0a4b52"><link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="icon-192.png"><title>')
r('</main>','</main><button id="kur" hidden style="position:fixed;left:16px;right:16px;bottom:92px;z-index:50;background:#e2a52e;color:#122a2e;font-weight:600;padding:16px;border-radius:14px;border:0;font-size:17px">Telefona yükle</button>')
r('</body>',"""<script>
{let ev;const k=document.getElementById("kur");addEventListener("beforeinstallprompt",e=>{e.preventDefault();ev=e;k.hidden=false});k.onclick=()=>{k.hidden=true;ev.prompt()};addEventListener("appinstalled",()=>{k.hidden=true});
if("serviceWorker"in navigator){const v=!!navigator.serviceWorker.controller;let y=0;const evde=()=>scrollY<300&&/^#?(oku)?$/.test(location.hash),yen=()=>{if(evde())location.reload();else y=1};
navigator.serviceWorker.register("sw.js").then(r=>{let s=Date.now();document.addEventListener("visibilitychange",()=>{if(document.hidden||Date.now()-s<36e5)return;s=Date.now();r.update().catch(()=>{});if(evde())location.reload()})}).catch(()=>{});
navigator.serviceWorker.addEventListener("controllerchange",()=>{if(v)yen()});addEventListener("hashchange",()=>{if(y&&evde())location.reload()})}}
</script></body>""")
open(O+'/index.html','w',encoding='utf-8').write(h)
fs=['./']+['img/'+f for f in sorted(os.listdir(O+'/img'))]+['ek/dersler.json','manifest.webmanifest','icon-192.png','icon-512.png']
json.dump({"name":"Seviyeli Arapça okuma","short_name":"Arapça Okuma","lang":"tr","id":"./","start_url":"./","scope":"./","display":"standalone","background_color":"#0a4b52","theme_color":"#0a4b52","icons":[{"src":f"icon-{n}.png","sizes":f"{n}x{n}","type":"image/png","purpose":p} for n in(192,512) for p in("any","maskable")]},open(O+'/manifest.webmanifest','w'),ensure_ascii=False,indent=1)
v=hashlib.sha1(h.encode()).hexdigest()[:8]
open(O+'/sw.js','w').write('const C="okuma-'+v+'",F='+json.dumps(fs)+r""";
self.addEventListener("install",e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F.map(u=>new Request(u,{cache:"reload"})))).then(()=>self.skipWaiting())));
self.addEventListener("activate",e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith("okuma-")&&x!=C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener("fetch",e=>{const q=e.request,u=new URL(q.url);if(q.method!="GET")return;if(u.origin==location.origin&&u.pathname.endsWith("dersler.json")){e.respondWith(fetch(q).then(n=>{if(n.ok){const k=n.clone();caches.open("ek").then(c=>c.put(u.pathname,k))}return n}).catch(()=>caches.open("ek").then(c=>c.match(u.pathname)).then(m=>m||caches.match(u.pathname))));return}const f=/^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname);if(u.origin!=location.origin&&!f)return;
e.respondWith(caches.match(q.mode=="navigate"?"./":q,{ignoreSearch:!f}).then(r=>r||fetch(q).then(n=>{if(f){const k=n.clone();caches.open("yazi").then(c=>c.put(q,k))}return n})))});
""")
open(O+'/README.md','w').write('# Seviyeli Arapça okuma\n\nTürkçe konuşanlar için A2–C1 Arapça okuma programı. Ders metinlerini ve harekelerini Claude yazmıştır; alıştırma içindir, kaynak olarak kullanılmaz.\n')
print(len(h),v)

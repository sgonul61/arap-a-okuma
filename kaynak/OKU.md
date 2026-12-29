# Nasıl güncellenir

- `kaynak/` programın aslıdır: `data.js`, `extra.js` dersler; `gramer.js` dil bilgisi; `links.js` bağlantılar; `app.js` çalışma; `style.css` görünüm.
- `ek/dersler.json` sonradan eklenen ders, alıştırma ve bağlantılardır. Uygulama her açılışta bunu okur.
- `index.html` ve `sw.js` elle değiştirilmez, `derle.py` üretir.

1. `python3 kaynak/esitle.py YYYY-AA-GG texts=dosya drills=dosya links=dosya` yeni içeriği işler.
2. `kaynak/` değiştiyse `python3 kaynak/derle.py claude.html` çalıştırılır. `claude.html`, Claude'daki sayfanın `index.html` dosyasıdır; depoya konmaz.
3. `python3 kaynak/dene.py` son satırda `TAMAM` yazmalıdır.
4. Commit, `git push origin main`.

Kayıt anahtarları (`w_ r_ h_ a_ p_ d_ v_ c_ k_ q_ x_ g_`), ders ve konu kimlikleri ile cümle/parça sırası değiştirilmez; kullanıcının puanları bunlara bağlıdır. Depoya kişisel bilgi, tez içeriği, anahtar veya şifre konmaz.

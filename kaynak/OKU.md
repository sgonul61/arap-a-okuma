# Nasıl güncellenir

- `kaynak/` programın aslıdır: `data.js`, `extra.js` dersler; `gramer.js` dil bilgisi; `links.js` bağlantılar; `app.js` çalışma; `style.css` görünüm.
- `ek/dersler.json` sonradan eklenen ders, alıştırma ve bağlantılardır. Uygulama her açılışta bunu okur.
- `index.html` ve `sw.js` elle değiştirilmez, `derle.py` üretir.

1. `python3 kaynak/esitle.py YYYY-AA-GG texts=dosya drills=dosya links=dosya` yeni içeriği işler.
2. `kaynak/` değiştiyse `python3 kaynak/derle.py claude.html` çalıştırılır. `claude.html`, Claude'daki sayfanın `index.html` dosyasıdır; depoya konmaz.
3. `python3 kaynak/dene.py` son satırda `TAMAM` yazmalıdır.
4. Commit, `git push origin main`.

Kayıt anahtarları (`w_ r_ h_ a_ p_ d_ v_ c_ k_ q_ x_ g_`), ders ve konu kimlikleri ile cümle/parça sırası değiştirilmez; kullanıcının puanları bunlara bağlıdır. Depoya kişisel bilgi, tez içeriği, anahtar veya şifre konmaz.

## Dış bağlantılarda Türkçe yardım (zorunlu, kullanıcı 1 Ocak 2027'de istedi)

Her yeni `links/<id>` belgesine şu alanlar da yazılır: `o` sayfayı okuyup kendi sözünle yazdığın 3-4 cümlelik Türkçe özet (cümle cümle aktarma, alıntı koyma; kurguysa kurgu olduğunu söyle), `w` metinden 10-12 kelime/ifade `["harekeli|Türkçe"]`, `v` videonun konuşma metni aynı sayfada varsa 1. Video seçerken el-Cezîre'nin learning.aljazeera.net sayfaları gibi altında Arapça tam metni olanları tercih et; Türkçesi yalnız böyle kesin elde edilir. Sayfanın metni veya tam tercümesi depoya ya da veritabanına kopyalanmaz. Eski bağlantıların yardımı `kaynak/tercume.js` içindedir.

## Kendiliğinden tercüme (1 Ocak 2027)
- Keşfet kartına dokununca yazılar doğrudan Türkçe açılır (`trh`); "Arapçası" aslını, "Özet ve kelimeler" ayrıntı sayfasını açar. Videolar ayrıntı sayfasına gider. Yeni bağlantılarda ek iş gerekmez.
- "Kendi metnini oku" bütün cümleleri kendiliğinden çevirir (`hepcev`). Bu davranışı geri alma.
- Sayfa `translate="no"` taşır: Chrome Arapça dersleri çevirmesin. Kaldırma.

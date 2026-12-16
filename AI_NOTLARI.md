# Yapay Zekâ Kullanım Kaydı (AI_NOTLARI.md)

Bu belge, **Güneş Arşivi** projesinin geliştirme sürecinde kullanılan yapay zekâ araçlarını, tam prompt metinlerini, karar gerekçelerini ve kendi sözlerimle yazılmış kod açıklamalarını içerir.

---

## Prompt Kayıtları

### Prompt 1 — Proje Mimarisi ve Dosya Planı
- **Tarih:** 2026-12-16
- **Kullanılan Araç:** Gemini
- **Amaç:** BPR201 Final Projesi isterlerine uygun klasör yapısı, veritabanı şeması ve sayfa akışını planlamak.
- **Promptun Tam Metni:**
  > BPR201 İnternet Tabanlı Programlama final projesi için Python Flask ve SQLite kullanarak kişisel bir film kataloğu web sitesi geliştirmek istiyorum. Klasör yapısını, schema.sql dosyasını ve 4 temel sayfanın (Ana Sayfa, İçerikler, Ekle, Hakkında) kabul ölçütlerini planlar mısın?
- **Alınan Yanıtın Özeti:** `app.py`, `schema.sql`, `seed.py`, `data/`, `templates/`, `static/` ve dokümantasyon dosyalarından oluşan modüler bir yapı önerildi; `icerik` tablosu için `id`, `baslik`, `aciklama`, `bilgi`, `olusturma` sütunları tanımlandı.
- **Kabul / Değiştirme Kararı ve Gerekçesi:** **Kabul edildi.** Önerilen yapı ödev yönergesindeki klasör düzeniyle birebir örtüştüğü ve şablon tekrarını `base.html` ile önlediği için doğrudan uygulandı.

### Prompt 2 — SQLite Veritabanı, Seed Verisi ve REST API Geliştirme
- **Tarih:** 2026-12-16
- **Kullanılan Araç:** Gemini
- **Amaç:** `seed.py` içerisine farklı türlerden ve 2024–2026 dönemi yeni filmlerden oluşan çeşitli bir veri seti hazırlamak ve `app.py` içinde GET/POST API uçlarını yazmak.
- **Promptun Tam Metni:**
  > Film sitesi için seed.py ve app.py dosyalarını yaz. İçinde bilim kurgu, animasyon, korku, dram ve 2024-2026 yıllarına ait yeni filmlerin (Dune Part Two, Anora, Mickey 17, F1, The Odyssey vb.) bulunduğu zengin bir başlangıç listesi olsun. POST /api/icerikler ucunda başlık boş gönderilirse 400 durum kodu döndürsün.
- **Alınan Yanıtın Özeti:** 18 farklı türde güncel ve ödüllü filmden oluşan `seed.py` betiği ile `GET /api/icerikler` ve `POST /api/icerikler` rotalarını barındıran `app.py` kodu üretildi.
- **Kabul / Değiştirme Kararı ve Gerekçesi:** **Değiştirilerek kabul edildi.** İlk öneride sadece başlık kontrolü vardı; veri bütünlüğünü artırmak için hem `baslik` hem `aciklama` alanlarının boş gönderilmesini engelleyen ek sunucu doğrulaması eklendi.

### Prompt 3 — Tarayıcı Tabanlı Anlık Arama ve Filtreleme (JavaScript)
- **Tarih:** 2026-12-16
- **Kullanılan Araç:** Gemini
- **Amaç:** Sayfa açılışında API'den çekilen filmleri tarayıcı belleğinde tutarak yalnızca film başlığına göre büyük/küçük harf duyarsız anlık arama yapmak.
- **Promptun Tam Metni:**
  > script.js dosyası için fetch('/api/icerikler') ile verileri bir kez çeken, arama kutusuna yazdıkça sadece kart başlıklarını büyük/küçük harf duyarsız ve baştaki/sondaki boşlukları yok sayarak filtreleyen JavaScript kodunu yaz. Sonuç sayacı güncellensin, eşleşme yoksa boş sonuç mesajı görünsün ve Temizle butonu tüm kartları geri getirsin.
- **Alınan Yanıtın Özeti:** `DOMContentLoaded` içinde `fetch` ile veriyi diziye alan, `input` olayında `.trim().toLocaleLowerCase('tr-TR')` kullanan ve eşleşme yoksa gizli uyarı kutusunu açan kod sağlandı.
- **Kabul / Değiştirme Kararı ve Gerekçesi:** **Kabul edildi.** Türkçe karakterlerin (`İ`, `ı`, `Ö`, `Ü`) doğru küçük harfe çevrilmesi için `toLocaleLowerCase("tr-TR")` kullanımı özellikle korundu.

### Prompt 4 — Duyarlı (Responsive) CSS ve 390 px Mobil Erişilebilirlik Düzeni
- **Tarih:** 2026-12-16
- **Kullanılan Araç:** Gemini
- **Amaç:** Ortak `style.css` dosyası oluşturmak, 390 px mobil genişlikte yatay taşmayı önlemek ve klavye (`Tab`) ile gezinme için görünür odak stili eklemek.
- **Promptun Tam Metni:**
  > Sinema temalı koyu tonlarda modern bir style.css yaz. Ortak üst menü tüm sayfalarda aynı görünsün. Ekran genişliği 390 px olduğunda hiçbir yatay taşma olmasın, kartlar tek sütuna düşsün ve klavye ile Tab tuşuyla gezinirken odaklanılan input ve butonlarda belirgin bir outline görünsün.
- **Alınan Yanıtın Özeti:** CSS Grid (`auto-fill, minmax(290px, 1fr)`), `@media (max-width: 480px)` kırılımı, `overflow-x: hidden` ve `:focus-visible` kuralları içeren stil dosyası oluşturuldu.
- **Kabul / Değiştirme Kararı ve Gerekçesi:** **Kabul edildi.** Mobil testlerde (390 px) yatay kaydırma çubuğu oluşmadığı doğrulandı.

### Prompt 5 — Hata Ayıklama ve XSS Güvenlik Kontrolü
- **Tarih:** 2026-12-16
- **Kullanılan Araç:** Gemini
- **Amaç:** Kullanıcı tarafından eklenen film başlığı veya açıklamasında HTML etiketleri girilmesi durumunda oluşabilecek XSS riskini gidermek ve veritabanı dosyası silindiğinde uygulamanın çökmesini önlemek.
- **Promptun Tam Metni:**
  > Kullanıcı Ekle formundan HTML kodu içeren bir başlık girerse kartlar render edilirken sayfa bozulmasın ve XSS oluşmasın. Ayrıca data/site.db dosyası henüz oluşturulmadan app.py çalıştırılırsa hata vermemesi için nasıl bir önlem alabiliriz?
- **Alınan Yanıtın Özeti:** JavaScript tarafında `escapeHTML` yardımcı fonksiyonu ve `app.py` tarafında her istek öncesi tabloyu kontrol eden `ensure_db()` fonksiyonu önerildi.
- **Kabul / Değiştirme Kararı ve Gerekçesi:** **Kabul edildi.** Hem güvenlik hem de sıfırdan kurulum kararlılığı açısından kritik olduğu için projeye dahil edildi.

---

## Kod Açıklamaları (Kendi Sözlerimle)

### 1. Event Listener Açıklaması (`static/script.js`)
**Dosya Adı:** `static/script.js`

```javascript
if (aramaKutusuEl) {
    aramaKutusuEl.addEventListener("input", filmleriFiltrele);
}
```

**Açıklama:**  
Bu kod bloğu, İçerikler sayfasındaki arama kutusuna (`#arama-kutusu`) bir olay dinleyicisi (event listener) bağlar. Kullanıcı klavyeden herhangi bir karakter girdiğinde, sildiğinde veya kutuya metin yapıştırdığında `"input"` olayı tetiklenir. Olay her tetiklendiğinde sayfa yeniden yüklenmeden `filmleriFiltrele` fonksiyonu çağrılır ve ekrandaki film kartları ile sonuç sayacı anında güncellenir.

### 2. Arama Filtreleme Koşulunun Açıklaması (`static/script.js`)
**Dosya Adı:** `static/script.js`

```javascript
const aranan = aramaKutusuEl.value.trim().toLocaleLowerCase("tr-TR");
const eslesenler = tumFilmler.filter((film) =>
    film.baslik.toLocaleLowerCase("tr-TR").includes(aranan)
);
```

**Açıklama:**  
Bu filtreleme koşulunda önce kullanıcının arama kutusuna yazdığı metnin başındaki ve sonundaki gereksiz boşluklar `.trim()` ile temizlenir ve Türkçe karakter kurallarına uygun şekilde `.toLocaleLowerCase("tr-TR")` ile küçük harfe dönüştürülür. Ardından daha önce API'den çekilmiş olan `tumFilmler` dizisi üzerinde `.filter()` metodu çalıştırılır; her filmin yalnızca `baslik` alanı küçük harfe çevrilerek aranan kelimeyi içerip içermediği (`.includes(aranan)`) kontrol edilir. Böylece açıklama kısmında geçen kelimeler aramayı etkilemez, yalnızca başlık eşleşmeleri listelenir.

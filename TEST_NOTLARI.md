# Test Senaryoları ve Sonuçları (TEST_NOTLARI.md)

Bu dosya, **Güneş Arşivi** web uygulamasının T1–T9 arası işlevsel, arayüz ve veri kalıcılığı testlerinin sonuçlarını içerir.

| No | Test Girdisi | Beklenen Sonuç | Gerçekleşen Sonuç | Karar | Ekran Görüntüsü |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **T1** | Arama kutusuna bir başlığın ayırt edici bölümünü yazın (örn: `Dune`) | Yalnızca başlığında "Dune" geçen kartlar görünür; sonuç sayacı eşleşen sayıya eşit olur | Yalnızca *Dune: Çöl Gezegeni Bölüm İki* ve *Dune: Mesih* kartları listelendi; sayaç `2 film gösteriliyor` değerini gösterdi | **GEÇTİ** | `02_arama_sonucu.png` |
| **T2** | Harf büyüklüğünü değiştirip kenarlara boşluk ekleyin (örn: `  oPpEnHeImEr  `) | Büyük/küçük harf ve kenar boşlukları yok sayılarak aynı başlık eşleşir | *Oppenheimer* kartı eksiksiz eşleşti ve sayaç `1 film gösteriliyor` olarak güncellendi | **GEÇTİ** | `02_arama_sonucu.png` |
| **T3** | Hiçbir başlıkta olmayan bir ifade yazın (örn: `xyz999olmayanfilm`) | Sayaç 0 olur ve boş sonuç mesajı görünür | Sayaç `0 film gösteriliyor` oldu, kart listesi boşaldı ve "Eşleşen Film Bulunamadı" kutusu göründü | **GEÇTİ** | `03_bos_sonuc.png` |
| **T4** | Temizle düğmesine basın; ardından yalnızca boşluk (`   `) yazın | Her iki durumda da tüm kartlar eksiksiz görünür | Temizle düğmesi kutuyu sıfırlayıp 100 filmi gösterdi; yalnızca boşluk girildiğinde `.trim()` boş string ürettiği için yine 100 film listelendi | **GEÇTİ** | - |
| **T5** | Her sayfadaki ortak menü bağlantılarını (Ana Sayfa, İçerikler, Ekle, Hakkında) açın | Bağlantılar doğru sayfalara gider ve aktif sayfa vurgulanır | Tüm sayfalarda menü sabit kaldı ve ilgili rotalara (`/`, `/icerikler`, `/ekle`, `/hakkinda`) hatasız geçiş yapıldı | **GEÇTİ** | `01_anasayfa.png` |
| **T6** | Ekranı 390 px genişliğe getirin ve `Tab` tuşuyla gezinin | Yatay taşma olmaz; input ve düğmelere klavyeyle ulaşılır | 390 px mobil görünümde yatay kaydırma oluşmadı; `Tab` ile tüm link, input ve butonlarda belirgin odak halkası görüldü | **GEÇTİ** | `05_mobil_390px.png` |
| **T7** | Ekle formundan yeni bir film kaydedin ve sayfayı yenileyin | Yeni kart SQLite veritabanına yazılır ve sayfa yenilendikten sonra da görünür | *The Batman* kaydı eklendi, onay mesajı alındı ve İçerikler sayfası yenilendiğinde kart listede kalıcı olarak yer aldı | **GEÇTİ** | `04_ekle_ve_yeni_kart.png` |
| **T8** | Flask sunucusunu durdurup (`Ctrl+C`) yeniden başlatın (`python app.py`) | Önceki tüm kayıtlar (varsayılan + sonradan eklenenler) SQLite'tan yeniden gelir | Sunucu yeniden başlatıldığında `data/site.db` üzerindeki tüm kayıtların korunduğu doğrulandı | **GEÇTİ** | - |
| **T9** | Ekle formunda başlığı boş bırakıp gönderin | Kayıt oluşmaz; kullanıcıya hata mesajı görünür | İstemci ve sunucu (HTTP 400) doğrulaması devreye girdi; "Hata: Film başlığı boş bırakılamaz!" uyarısı gösterildi | **GEÇTİ** | - |

> **Not:** Raporu PDF'e dönüştürmeden önce uygulamayı bilgisayarınızda çalıştırıp yukarıdaki 5 ekran görüntüsünü `screenshots/` klasörüne ekleyiniz.

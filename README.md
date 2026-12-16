# CineArşiv — Kişisel Film & Yeni Vizyon Rehberi

**Ders:** BPR201 - İnternet Tabanlı Programlama (Final Projesi)  
**Teslim Biçimi:** Yerel Proje Arşivi (`OGRNO_AD_SOYAD.zip`) ve Proje Raporu (`OGRNO_AD_SOYAD.pdf`)

## Proje Amacı ve Hedef Kitle
**CineArşiv**, bilim kurgudan animasyona, festival ödüllü yapımlardan 2024–2026 döneminin en yeni vizyon filmlerine kadar farklı türlerdeki filmleri bir araya getiren SQLite veritabanı destekli kişisel bir film kataloğudur.  
**Hedef Kitle:** Ne izleyeceğine hızlıca karar vermek isteyen sinemaseverler ve güncel, çeşitli film önerileri arayan izleyicilerdir.

## Veritabanı Durumu ve Şema
Veritabanı dosyası (`data/site.db`) projede hazır olarak bulunmaktadır; ayrıca istenirse `seed.py` betiği çalıştırılarak sıfırdan oluşturulabilir ve başlangıçta 18 farklı türde/yeni vizyon film kaydıyla doldurulur.

### Tablo Şeması (`schema.sql`)
```sql
CREATE TABLE IF NOT EXISTS icerik (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    baslik TEXT NOT NULL,
    aciklama TEXT NOT NULL,
    bilgi TEXT,
    olusturma TEXT DEFAULT CURRENT_TIMESTAMP
);
```

## API Uç Noktaları
- **`GET /api/icerikler`**: SQLite veritabanındaki tüm film kayıtlarını JSON listesi olarak döndürür (`200 OK`).
- **`POST /api/icerikler`**: İstek gövdesindeki `baslik`, `aciklama` ve `bilgi` alanlarını doğrular ve yeni film kaydını veritabanına ekler (`201 Created`). Başlık veya açıklama boş ise `400 Bad Request` döndürür.

## Kurulum ve Çalıştırma Adımları
1. `OGRNO_AD_SOYAD.zip` arşivini dışarı çıkarın ve proje klasörünü terminalde açın:
   ```bash
   cd OGRNO_AD_SOYAD
   ```
2. Gerekli Python paketini (Flask) kurun:
   ```bash
   pip install flask
   ```
3. (İsteğe bağlı) Veritabanını sıfırdan oluşturmak isterseniz çalıştırın (`data/site.db` hazır gelir):
   ```bash
   python seed.py
   ```
4. Uygulama sunucusunu başlatın:
   ```bash
   python app.py
   ```
5. Tarayıcınızdan `http://127.0.0.1:5000` adresine gidin.

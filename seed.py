import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
DB_PATH = os.path.join(DATA_DIR, "site.db")
SCHEMA_PATH = os.path.join(BASE_DIR, "schema.sql")

FILMLER = [
    (
        "Dune: Çöl Gezegeni Bölüm İki (Dune: Part Two)",
        "Paul Atreides, ailesini yok eden komploculardan intikam almak için Chani ve Fremenlerle birleşirken sevdiği kadın ile evrenin kaderi arasında kritik bir seçim yapmak zorunda kalır.",
        "Bilim Kurgu / Macera | 2024 | Yönetmen: Denis Villeneuve | IMDb: 8.5"
    ),
    (
        "Anora",
        "Brooklyn'de yaşayan genç bir kadının, Rus bir oligarkın oğluyla aniden evlenmesiyle başlayan peri masalı, ailenin evliliği iptal ettirmek üzere New York'a gelmesiyle kaosa dönüşür.",
        "Dram / Komedi | 2024 | Yönetmen: Sean Baker | Oscar En İyi Film"
    ),
    (
        "Ters Yüz 2 (Inside Out 2)",
        "Artık bir ergen olan Riley'nin zihnindeki kontrol merkezi, beklenmedik bir anda yıkılıp yerini Kaygı, Gıpta, Bıkkınlık ve Utanç gibi yepyeni duygulara bırakır.",
        "Animasyon / Aile | 2024 | Yönetmen: Kelsey Mann | IMDb: 7.6"
    ),
    (
        "Vahşi Robot (The Wild Robot)",
        "Issız bir adaya düşen gelişmiş robot Roz, zorlu doğa koşullarına uyum sağlamayı öğrenirken adadaki hayvanlarla bağ kurar ve öksüz bir kaz yavrusunun koruyucusu olur.",
        "Animasyon / Bilim Kurgu | 2024 | Yönetmen: Chris Sanders | IMDb: 8.2"
    ),
    (
        "Cevher (The Substance)",
        "Yaşı ilerlediği için işinden kovulan eski bir yıldız, kendisinin daha genç ve kusursuz bir versiyonunu yaratan gizemli bir karaborsa ilacını kullanmaya başlar.",
        "Korku / Bilim Kurgu | 2024 | Yönetmen: Coralie Fargeat | Cannes Ödüllü"
    ),
    (
        "Nosferatu",
        "19. yüzyıl Almanya'sında genç bir kadın ile ona saplantılı bir şekilde aşık olan kadim Transilvanya vampiri Kont Orlok arasındaki karanlık ve gotik korku hikayesi.",
        "Gotik Korku / Gerilim | 2024 | Yönetmen: Robert Eggers | IMDb: 7.5"
    ),
    (
        "Konsey (Conclave)",
        "Papa'nın beklenmedik ölümünün ardından dünyanın dört bir yanından gelen kardinaller, Vatikan'da kapalı kapılar ardında yeni lideri seçmek üzere toplanırken derin sırlar açığa çıkar.",
        "Gizem / Gerilim | 2024 | Yönetmen: Edward Berger | IMDb: 7.4"
    ),
    (
        "Mickey 17",
        "Buz dünyası Niflheim'ı kolonileştirmek için gönderilen keşif ekibinde 'harcanabilir' olarak görev yapan Mickey, her öldüğünde anıları korunarak yeni bir bedende klonlanır.",
        "Bilim Kurgu / Kara Mizah | 2025 | Yönetmen: Bong Joon-ho | Yeni Vizyon"
    ),
    (
        "Sinners (Günahkârlar)",
        "Sorunlu geçmişlerini geride bırakıp memleketlerine dönen ikiz kardeşler, kasabada onları bekleyen çok daha büyük ve doğaüstü bir kötülükle yüzleşmek zorunda kalır.",
        "Doğaüstü Korku / Dram | 2025 | Yönetmen: Ryan Coogler | Yeni Vizyon"
    ),
    (
        "F1",
        "1990'larda geçirdiği korkunç kazanın ardından pistlerden uzaklaşan eski Formula 1 pilotu Sonny Hayes, zor durumdaki bir takıma ve genç çaylak pilota akıl hocalığı yapmak için geri döner.",
        "Spor / Aksiyon | 2025 | Yönetmen: Joseph Kosinski | Yeni Vizyon"
    ),
    (
        "28 Yıl Sonra (28 Years Later)",
        "Öfke virüsünün biyolojik silah laboratuvarından sızmasının üzerinden neredeyse otuz yıl geçmişken, karantinadaki anakarada hayatta kalan bir grubun tehlikeli yolculuğu başlar.",
        "Post-Apokaliptik Korku | 2025 | Yönetmen: Danny Boyle | Yeni Vizyon"
    ),
    (
        "Superman",
        "Clark Kent, Kripton mirası ile Smallville'deki insani yetiştirilme tarzını dengelemeye çalışırken hakikat ve adaletin sembolü olarak yeni bir çağda sınav verir.",
        "Süper Kahraman / Aksiyon | 2025 | Yönetmen: James Gunn | Yeni Vizyon"
    ),
    (
        "The Odyssey (Odysseia)",
        "Truva Savaşı'nın ardından İthaka kralı Odysseus'un evine dönmek için çıktığı, mitolojik canavarlar ve tanrıların gazabıyla dolu on yıllık destansı deniz yolculuğu.",
        "Epik / Fantastik | 2026 | Yönetmen: Christopher Nolan | Yakında / Yeni"
    ),
    (
        "Project Hail Mary (Kurtuluş Projesi)",
        "Güneş'in sönmesini engellemek için ışık yılları uzağa gönderilen bir astronot, uzay gemisinde hafızasını kaybetmiş halde uyanır ve insanlığı kurtarmak için beklenmedik bir müttefik bulur.",
        "Bilim Kurgu / Macera | 2026 | Yönetmen: Phil Lord & Christopher Miller | Yeni"
    ),
    (
        "Dune: Mesih (Dune: Messiah)",
        "İmparator olarak tahta çıkan Paul Atreides, kendi adına başlatılan galaktik cihadın sonuçları ve saray içi entrikalarla yüzleşirken trajik bir kaderle karşı karşıya kalır.",
        "Bilim Kurgu / Dram | 2026 | Yönetmen: Denis Villeneuve | Yeni"
    ),
    (
        "Oppenheimer",
        "Amerikalı teorik fizikçi J. Robert Oppenheimer'ın Manhattan Projesi kapsamındaki rolü ve ilk nükleer silahların geliştirilme sürecinin çarpıcı biyografisi.",
        "Biyografi / Tarih | 2023 | Yönetmen: Christopher Nolan | 7 Oscar Ödüllü"
    ),
    (
        "Örümcek-Adam: Örümcek-Evrenine Geçiş",
        "Miles Morales, çoklu evrenleri koruyan Örümcek-İnsanlar ekibiyle tanışır; ancak yeni bir tehditle nasıl başa çıkılacağı konusunda kahramanlar arasında büyük bir fikir ayrılığı doğar.",
        "Animasyon / Aksiyon | 2023 | Yönetmen: Joaquim Dos Santos | IMDb: 8.6"
    ),
    (
        "Parazit (Parasite)",
        "Yoksul Kim ailesinin tüm fertleri, kendilerini nitelikli bireyler olarak tanıtarak zengin Park ailesinin malikanesinde tek tek işe girer; ancak bodrumdaki sır her şeyi altüst eder.",
        "Gerilim / Kara Mizah | 2019 | Yönetmen: Bong Joon-ho | Altın Palmiye"
    )
]

def init_db():
    os.makedirs(DATA_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        conn.executescript(f.read())
    
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM icerik")
    count = cursor.fetchone()[0]
    
    if count == 0:
        cursor.executemany(
            "INSERT INTO icerik (baslik, aciklama, bilgi) VALUES (?, ?, ?)",
            FILMLER
        )
        conn.commit()
        print(f"Veritabanı başarıyla oluşturuldu ve {len(FILMLER)} film eklendi: {DB_PATH}")
    else:
        print(f"Veritabanında zaten {count} kayıt mevcut.")
    conn.close()

if __name__ == "__main__":
    init_db()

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
    ),
    (
        "Esaretin Bedeli (The Shawshank Redemption)",
        "Haksız yere hapse gönderilen Andy, Shawshank Hapishanesi'nde dostluk kurar ve özgürlüğe dair umudunu yıllarca korur.",
        "Dram | 1994 | Yönetmen: Frank Darabont"
    ),
    (
        "Baba (The Godfather)",
        "Corleone ailesinin lideri yaşlanırken oğlu Michael, aile işlerinin ve kendi geleceğinin sorumluluğuyla karşı karşıya kalır.",
        "Suç / Dram | 1972 | Yönetmen: Francis Ford Coppola"
    ),
    (
        "Kara Şövalye (The Dark Knight)",
        "Batman, Gotham'ı kaosa sürükleyen Joker'i durdurmaya çalışırken adalet anlayışı ve şehrin güvenliği ağır bir sınavdan geçer.",
        "Aksiyon / Suç | 2008 | Yönetmen: Christopher Nolan"
    ),
    (
        "Baba 2 (The Godfather Part II)",
        "Michael Corleone ailesinin gücünü büyütmeye çalışırken, genç Vito Corleone'nin Sicilya'dan Amerika'ya uzanan geçmişi anlatılır.",
        "Suç / Dram | 1974 | Yönetmen: Francis Ford Coppola"
    ),
    (
        "12 Öfkeli Adam (12 Angry Men)",
        "Bir jüri üyesi, diğer üyeleri kanıtları yeniden değerlendirmeye ikna ederek genç bir sanığın kaderini değiştirmeye çalışır.",
        "Dram / Mahkeme | 1957 | Yönetmen: Sidney Lumet"
    ),
    (
        "Schindler'in Listesi (Schindler's List)",
        "İkinci Dünya Savaşı sırasında Alman iş insanı Oskar Schindler, fabrikasında çalıştırdığı Yahudileri soykırımdan kurtarmaya çalışır.",
        "Tarih / Dram | 1993 | Yönetmen: Steven Spielberg"
    ),
    (
        "Yüzüklerin Efendisi: Kralın Dönüşü",
        "Orta Dünya'nın orduları son savaş için toplanırken Frodo ve Sam, Tek Yüzük'ü yok etmek üzere Mordor'a ilerler.",
        "Fantastik / Macera | 2003 | Yönetmen: Peter Jackson"
    ),
    (
        "Ucuz Roman (Pulp Fiction)",
        "Los Angeles'ta birbirine dolanan suç hikâyeleri, iki tetikçi, bir boksör ve bir gangster çiftinin beklenmedik seçimlerini izler.",
        "Suç / Kara Mizah | 1994 | Yönetmen: Quentin Tarantino"
    ),
    (
        "İyi, Kötü ve Çirkin (The Good, the Bad and the Ugly)",
        "Üç silahşor, Amerikan İç Savaşı'nın ortasında saklı altınların peşine düşer ve birbirlerine güvenmeden yarışır.",
        "Western / Macera | 1966 | Yönetmen: Sergio Leone"
    ),
    (
        "Forrest Gump",
        "İyi kalpli Forrest, hayatı boyunca karşılaştığı insanlarla kurduğu bağlar sayesinde yakın tarihin önemli olaylarına tanıklık eder.",
        "Dram / Romantik | 1994 | Yönetmen: Robert Zemeckis"
    ),
    (
        "Dövüş Kulübü (Fight Club)",
        "Uykusuzluk çeken bir ofis çalışanı, karizmatik Tyler Durden'la tanışınca yeraltı dövüş kulübünün giderek büyüyen dünyasına girer.",
        "Dram / Gerilim | 1999 | Yönetmen: David Fincher"
    ),
    (
        "Başlangıç (Inception)",
        "Rüyalarına girerek sır çalan Dom Cobb, bu kez bir fikri hedefinin zihnine yerleştirmek için tehlikeli bir ekip kurar.",
        "Bilim Kurgu / Aksiyon | 2010 | Yönetmen: Christopher Nolan"
    ),
    (
        "Yıldızlararası (Interstellar)",
        "Dünya yaşanmaz hale gelirken bir pilot, insanlık için yeni bir yuva bulmak üzere solucan deliğinden geçen keşif ekibine katılır.",
        "Bilim Kurgu / Dram | 2014 | Yönetmen: Christopher Nolan"
    ),
    (
        "Matrix",
        "Bilgisayar korsanı Neo, yaşadığı dünyanın gerçekliğini sorgulatan bir grupla tanışır ve insanlığın kaderini öğrenir.",
        "Bilim Kurgu / Aksiyon | 1999 | Yönetmen: Lana ve Lilly Wachowski"
    ),
    (
        "Yüzüklerin Efendisi: Yüzük Kardeşliği",
        "Hobbit Frodo, karanlık güçlerin peşindeki Tek Yüzük'ü yok etmek için farklı halklardan oluşan bir yolculuk ekibine katılır.",
        "Fantastik / Macera | 2001 | Yönetmen: Peter Jackson"
    ),
    (
        "Yüzüklerin Efendisi: İki Kule",
        "Kardeşlik dağılmışken Frodo ve Sam yüzüğü Mordor'a taşır; diğer yol arkadaşları ise Rohan'ı yaklaşan savaşa hazırlar.",
        "Fantastik / Macera | 2002 | Yönetmen: Peter Jackson"
    ),
    (
        "Yıldız Savaşları: İmparator (The Empire Strikes Back)",
        "İsyancı ittifakı İmparatorluk'tan kaçarken Luke Skywalker, Jedi eğitimine başlar ve ailesinin geçmişine dair sarsıcı bir gerçekle yüzleşir.",
        "Bilim Kurgu / Macera | 1980 | Yönetmen: Irvin Kershner"
    ),
    (
        "Yıldız Savaşları: Yeni Bir Umut",
        "Genç Luke Skywalker, Prenses Leia'yı kurtarmak ve galaksiyi tehdit eden Ölüm Yıldızı'na karşı direnişe katılmak için yola çıkar.",
        "Bilim Kurgu / Macera | 1977 | Yönetmen: George Lucas"
    ),
    (
        "Gladyatör (Gladiator)",
        "Ailesini kaybedip köle edilen Romalı general Maximus, arenada yükselerek İmparator Commodus'tan hesap sormaya çalışır.",
        "Tarih / Aksiyon | 2000 | Yönetmen: Ridley Scott"
    ),
    (
        "Er Ryan'ı Kurtarmak (Saving Private Ryan)",
        "Normandiya çıkarmasının ardından bir Amerikan birliği, savaşta kardeşlerini kaybeden bir askeri bulup evine göndermekle görevlendirilir.",
        "Savaş / Dram | 1998 | Yönetmen: Steven Spielberg"
    ),
    (
        "Sessiz Bir Yer (A Quiet Place)",
        "Sesle avlanan yaratıkların dünyasında bir aile, hayatta kalabilmek için her adımını sessizce atmak zorundadır.",
        "Korku / Gerilim | 2018 | Yönetmen: John Krasinski"
    ),
    (
        "Kuzuların Sessizliği (The Silence of the Lambs)",
        "Genç FBI ajanı Clarice Starling, bir seri katili yakalamak için hapisteki Hannibal Lecter'dan yardım ister.",
        "Gerilim / Suç | 1991 | Yönetmen: Jonathan Demme"
    ),
    (
        "Piyanist (The Pianist)",
        "Polonyalı piyanist Władysław Szpilman, Varşova'nın işgali sırasında ailesinden ayrı düşer ve hayatta kalmaya çalışır.",
        "Biyografi / Savaş | 2002 | Yönetmen: Roman Polanski"
    ),
    (
        "Hayat Güzeldir (Life Is Beautiful)",
        "Bir baba, toplama kampında oğlunu korumak için yaşadıkları korkunç gerçekliği bir oyuna dönüştürür.",
        "Dram / Komedi | 1997 | Yönetmen: Roberto Benigni"
    ),
    (
        "Amélie",
        "Paris'te içine kapanık bir garson, çevresindeki insanların hayatlarını küçük ve yaratıcı iyiliklerle güzelleştirmeye karar verir.",
        "Romantik / Komedi | 2001 | Yönetmen: Jean-Pierre Jeunet"
    ),
    (
        "Can Dostum (Good Will Hunting)",
        "Olağanüstü matematik yeteneğine sahip genç Will, bir terapistin desteğiyle geçmişi ve geleceği hakkında kararlar almaya başlar.",
        "Dram / Romantik | 1997 | Yönetmen: Gus Van Sant"
    ),
    (
        "Ölü Ozanlar Derneği (Dead Poets Society)",
        "Yeni edebiyat öğretmeni, öğrencilerini şiir ve kendi seslerini bulmaları için cesaretlendirerek okulun katı düzenine meydan okur.",
        "Dram | 1989 | Yönetmen: Peter Weir"
    ),
    (
        "Yeşil Yol (The Green Mile)",
        "Bir hapishane görevlisi, idam mahkûmu John Coffey'nin gizemli yeteneğini keşfettikçe adalet ve merhameti sorgular.",
        "Fantastik / Dram | 1999 | Yönetmen: Frank Darabont"
    ),
    (
        "Prestij (The Prestige)",
        "Londra'da rekabet eden iki sihirbaz, en büyük illüzyonu yaratmak uğruna mesleklerini ve hayatlarını tehlikeye atar.",
        "Gizem / Dram | 2006 | Yönetmen: Christopher Nolan"
    ),
    (
        "Akıl Oyunları (A Beautiful Mind)",
        "Matematikçi John Nash, parlak akademik kariyeri ile gerçeklik algısını etkileyen hastalığı arasında denge kurmaya çalışır.",
        "Biyografi / Dram | 2001 | Yönetmen: Ron Howard"
    ),
    (
        "Parmaklıklar Ardında (Cool Hand Luke)",
        "İnatçı Luke, hapishanenin katı kurallarına boyun eğmeyerek diğer mahkûmlar için bir umut ve direniş sembolüne dönüşür.",
        "Dram | 1967 | Yönetmen: Stuart Rosenberg"
    ),
    (
        "Bir Zamanlar Anadolu'da",
        "Anadolu bozkırında bir cinayet zanlısını arayan ekip, gece boyunca ilerlerken kendi hayatlarına ve sırlarına da yaklaşır.",
        "Dram / Suç | 2011 | Yönetmen: Nuri Bilge Ceylan"
    ),
    (
        "Ayla",
        "Kore Savaşı'nda görev yapan Türk askeri Süleyman, savaş alanında bulduğu küçük bir kızla unutulmaz bir bağ kurar.",
        "Tarih / Dram | 2017 | Yönetmen: Can Ulkay"
    ),
    (
        "Babam ve Oğlum",
        "Yıllar sonra baba evine dönen Sadık, küçük oğlu Deniz'le birlikte ailesiyle geçmişten kalan kırgınlıkları aşmaya çalışır.",
        "Dram / Aile | 2005 | Yönetmen: Çağan Irmak"
    ),
    (
        "Eşkıya",
        "Yıllar sonra cezaevinden çıkan Baran, İstanbul'da kaybettiği aşkını ararken genç Cumali'yle yolları kesişir.",
        "Suç / Dram | 1996 | Yönetmen: Yavuz Turgul"
    ),
    (
        "G.O.R.A.",
        "Dünyalı bir halı tüccarı uzaylılar tarafından kaçırılır ve G.O.R.A. gezegeninde komik bir kurtuluş planı yapar.",
        "Bilim Kurgu / Komedi | 2004 | Yönetmen: Ömer Faruk Sorak"
    ),
    (
        "Vizontele",
        "Televizyonun ilk kez ulaşacağı küçük bir kasabada, belediye başkanı ve kasaba halkı yeni teknolojiyle tanışmaya hazırlanır.",
        "Komedi / Dram | 2001 | Yönetmen: Yılmaz Erdoğan"
    ),
    (
        "Kış Uykusu",
        "Kapadokya'da otel işleten eski oyuncu Aydın, kış boyunca eşi ve çevresindekilerle ilişkisini yeniden değerlendirmek zorunda kalır.",
        "Dram | 2014 | Yönetmen: Nuri Bilge Ceylan | Altın Palmiye"
    ),
    (
        "Aşk (Her)",
        "Yalnız bir yazar, gelişmiş bir işletim sistemiyle yakınlık kurar ve insan ilişkilerinin anlamını yeniden düşünür.",
        "Bilim Kurgu / Romantik | 2013 | Yönetmen: Spike Jonze"
    ),
    (
        "Yerçekimi (Gravity)",
        "Uzay yürüyüşü sırasında yaşanan bir kaza, iki astronotu Dünya'ya dönebilmek için zorlu bir mücadeleye sürükler.",
        "Bilim Kurgu / Gerilim | 2013 | Yönetmen: Alfonso Cuarón"
    ),
    (
        "Marslı (The Martian)",
        "Mars'ta tek başına kaldığını düşünen bir astronot, zekâsını ve sınırlı kaynaklarını kullanarak hayatta kalmaya çalışır.",
        "Bilim Kurgu / Macera | 2015 | Yönetmen: Ridley Scott"
    ),
    (
        "Arrival (Geliş)",
        "Gizemli uzay araçları Dünya'ya indiğinde bir dilbilimci, ziyaretçilerle iletişim kurup olası bir küresel çatışmayı önlemeye çalışır.",
        "Bilim Kurgu / Dram | 2016 | Yönetmen: Denis Villeneuve"
    ),
    (
        "Blade Runner 2049",
        "Bir replikant avcısı, geçmişin izlerini sürerken insanlığın geleceğini değiştirebilecek gizli bir keşfe ulaşır.",
        "Bilim Kurgu / Gizem | 2017 | Yönetmen: Denis Villeneuve"
    ),
    (
        "Mad Max: Fury Road",
        "Çorak bir gelecekte Max, zalim bir hükümdardan kaçan Furiosa ve bir grup yolcuya çöl boyunca eşlik eder.",
        "Aksiyon / Macera | 2015 | Yönetmen: George Miller"
    ),
    (
        "Whiplash",
        "Genç bir davulcu, mükemmel olma arzusu ve acımasız bir eğitmenin baskısı arasında müzik kariyerini sürdürür.",
        "Dram / Müzik | 2014 | Yönetmen: Damien Chazelle"
    ),
    (
        "La La Land",
        "Los Angeles'ta yolları kesişen bir caz müzisyeni ve oyuncu, aşklarıyla hayallerini aynı anda gerçekleştirmeye çalışır.",
        "Müzikal / Romantik | 2016 | Yönetmen: Damien Chazelle"
    ),
    (
        "Moonlight",
        "Miami'de büyüyen genç bir adam, çocukluktan yetişkinliğe uzanan hayatında kimliğini ve aidiyetini keşfeder.",
        "Dram | 2016 | Yönetmen: Barry Jenkins"
    ),
    (
        "Ay Işığı Krallığı (Moonrise Kingdom)",
        "İki çocuk gizlice kaçınca New England adasındaki kasaba halkı onları bulmak için seferber olur.",
        "Komedi / Macera | 2012 | Yönetmen: Wes Anderson"
    ),
    (
        "Büyük Budapeşte Oteli",
        "Bir otel görevlisi ve genç çırağı, değerli bir tablonun etrafında gelişen miras kavgasına karışır.",
        "Komedi / Macera | 2014 | Yönetmen: Wes Anderson"
    ),
    (
        "Ruhların Kaçışı (Spirited Away)",
        "Ailesi gizemli bir dünyada mahsur kalan Chihiro, onları kurtarmak için ruhların işlettiği bir hamamda çalışmaya başlar.",
        "Animasyon / Fantastik | 2001 | Yönetmen: Hayao Miyazaki"
    ),
    (
        "Komşum Totoro",
        "Kırsala taşınan iki kardeş, ormanın büyülü ruhlarıyla tanışarak yeni evlerinde unutulmaz bir maceraya çıkar.",
        "Animasyon / Aile | 1988 | Yönetmen: Hayao Miyazaki"
    ),
    (
        "Prenses Mononoke",
        "Orman ruhlarıyla demir kasabası arasındaki çatışmada genç Ashitaka, doğa ve insanlık arasında denge arar.",
        "Animasyon / Fantastik | 1997 | Yönetmen: Hayao Miyazaki"
    ),
    (
        "Oyuncak Hikâyesi (Toy Story)",
        "Andy'nin oyuncakları, yeni bir oyuncak eve geldiğinde değişen düzenlerine uyum sağlamaya çalışır.",
        "Animasyon / Komedi | 1995 | Yönetmen: John Lasseter"
    ),
    (
        "Kayıp Balık Nemo",
        "Oğlunu arayan endişeli palyaço balığı Marlin, unutkan Dory ile okyanusu aşan bir yolculuğa çıkar.",
        "Animasyon / Aile | 2003 | Yönetmen: Andrew Stanton"
    ),
    (
        "Yukarı Bak (Up)",
        "Yaşlı Carl, evini balonlarla havalandırıp Güney Amerika'ya doğru yola çıkar; beklenmedik bir yolcu ona eşlik eder.",
        "Animasyon / Macera | 2009 | Yönetmen: Pete Docter"
    ),
    (
        "Coco",
        "Müzisyen olmayı isteyen Miguel, Ölüler Diyarı'nda ailesinin geçmişini ve müziğin önemini keşfeder.",
        "Animasyon / Müzik | 2017 | Yönetmen: Lee Unkrich"
    ),
    (
        "WALL-E",
        "Dünya'yı temizlemekle görevli küçük bir robot, uzaydan gelen EVE ile tanışınca insanlığın geleceği için yola çıkar.",
        "Animasyon / Bilim Kurgu | 2008 | Yönetmen: Andrew Stanton"
    ),
    (
        "Aslan Kral (The Lion King)",
        "Genç aslan Simba, babasının ölümünden sonra sürgüne gider ve bir gün yuvasına dönüp sorumluluklarını üstlenir.",
        "Animasyon / Macera | 1994 | Yönetmen: Roger Allers ve Rob Minkoff"
    ),
    (
        "Ratatuy",
        "Paris'te yaşayan yemek tutkunu bir fare, genç bir mutfak çalışanıyla ortaklık kurarak şef olma hayalini kovalar.",
        "Animasyon / Komedi | 2007 | Yönetmen: Brad Bird"
    ),
    (
        "Örümcek-Adam: Eve Dönüş (Spider-Man: Homecoming)",
        "Peter Parker, okul hayatını sürdürürken mahalle kahramanı olmanın ve yeni bir düşmanla yüzleşmenin yollarını arar.",
        "Süper Kahraman / Aksiyon | 2017 | Yönetmen: Jon Watts"
    ),
    (
        "Demir Adam (Iron Man)",
        "Mucit Tony Stark, kaçırıldıktan sonra geliştirdiği zırhla yeni bir kahraman kimliği ve sorumluluk edinir.",
        "Süper Kahraman / Bilim Kurgu | 2008 | Yönetmen: Jon Favreau"
    ),
    (
        "Galaksinin Koruyucuları",
        "Bir grup uyumsuz maceracı, güçlü bir eserin galaksiyi tehdit etmesini engellemek için istemeden bir araya gelir.",
        "Bilim Kurgu / Komedi | 2014 | Yönetmen: James Gunn"
    ),
    (
        "Logan",
        "Yorgun bir Logan, genç bir mutantı güvenli bir yere ulaştırmak için son bir yolculuğa çıkar.",
        "Süper Kahraman / Dram | 2017 | Yönetmen: James Mangold"
    ),
    (
        "Joker",
        "Gotham'da görmezden gelinen Arthur Fleck, yaşadığı zorlukların ardından şehrin düzenini sarsan bir figüre dönüşür.",
        "Suç / Dram | 2019 | Yönetmen: Todd Phillips"
    ),
    (
        "Get Out (Kapan)",
        "Genç bir fotoğrafçı, kız arkadaşının ailesiyle tanışmak için gittiği evde giderek tekinsizleşen olaylarla karşılaşır.",
        "Korku / Gizem | 2017 | Yönetmen: Jordan Peele"
    ),
    (
        "Ayin (Hereditary)",
        "Bir aile, büyükanne öldükten sonra ortaya çıkan sırlar ve açıklanması güç olaylarla yüzleşir.",
        "Korku / Dram | 2018 | Yönetmen: Ari Aster"
    ),
    (
        "Truman Show",
        "Sıradan bir hayat yaşadığını sanan Truman, çevresindeki tuhaflıkları fark ettikçe dünyasının gerçekliğini sorgular.",
        "Dram / Bilim Kurgu | 1998 | Yönetmen: Peter Weir"
    ),
    (
        "Bugün Aslında Dündü (Groundhog Day)",
        "Kendini aynı günü tekrar tekrar yaşarken bulan bir hava durumu sunucusu, döngüyü kırmanın yolunu arar.",
        "Fantastik / Komedi | 1993 | Yönetmen: Harold Ramis"
    ),
    (
        "Palm Springs",
        "Bir düğünde karşılaşan iki yabancı, aynı günü yeniden yaşadıkları tuhaf bir zaman döngüsünde yakınlaşır.",
        "Romantik / Komedi | 2020 | Yönetmen: Max Barbakow"
    ),
    (
        "Before Sunrise",
        "Viyana treninde tanışan iki genç, birlikte geçirdikleri bir gecede şehirde yürüyüp hayat ve aşk üzerine konuşur.",
        "Romantik / Dram | 1995 | Yönetmen: Richard Linklater"
    ),
    (
        "Küçük Kadınlar (Little Women)",
        "March kardeşler, Amerikan İç Savaşı sonrasındaki yıllarda büyürken kendi hayallerini ve aile bağlarını keşfeder.",
        "Dram / Romantik | 2019 | Yönetmen: Greta Gerwig"
    ),
    (
        "Barbie",
        "Barbie ve Ken, renkli Barbieland'den gerçek dünyaya geçince kimlik ve yaşam üzerine yeni sorularla karşılaşır.",
        "Fantastik / Komedi | 2023 | Yönetmen: Greta Gerwig"
    ),
    (
        "Django Zincirsiz (Django Unchained)",
        "Özgürlüğüne kavuşan Django, bir ödül avcısıyla birlikte eşini kurtarmak için tehlikeli bir plantasyona gider.",
        "Western / Dram | 2012 | Yönetmen: Quentin Tarantino"
    ),
    (
        "Kara Panter (Black Panther)",
        "T'Challa, Wakanda'nın kralı olduğunda ülkesini korumak ve gücünü dünyayla nasıl paylaşacağını belirlemek zorunda kalır.",
        "Süper Kahraman / Aksiyon | 2018 | Yönetmen: Ryan Coogler"
    ),
    (
        "Kayıp Kız (Gone Girl)",
        "Eşinin kaybolmasıyla baş şüpheli haline gelen Nick, medyanın ve polisin baskısı altında evliliğinin sırlarıyla yüzleşir.",
        "Gizem / Gerilim | 2014 | Yönetmen: David Fincher"
    ),
    (
        "Zindan Adası (Shutter Island)",
        "Bir polis dedektifi, kayıp bir hastayı araştırmak için ulaştığı adadaki akıl hastanesinde tuhaf sırları çözmeye çalışır.",
        "Gizem / Gerilim | 2010 | Yönetmen: Martin Scorsese"
    ),
    (
        "Yedi (Se7en)",
        "İki dedektif, kurbanlarını yedi ölümcül günaha göre seçen bir seri katilin izini sürer.",
        "Suç / Gerilim | 1995 | Yönetmen: David Fincher"
    ),
    (
        "Geleceğe Dönüş (Back to the Future)",
        "Genç Marty McFly, zamanda yolculuk yapan bir araçla geçmişe gidince kendi ailesinin geleceğini kurtarmaya çalışır.",
        "Bilim Kurgu / Komedi | 1985 | Yönetmen: Robert Zemeckis"
    ),
    (
        "Jurassic Park",
        "Bilim insanları, dinozorların yeniden yaratıldığı bir adadaki tema parkını açılıştan önce ziyaret eder; güvenlik sistemi çöker.",
        "Macera / Bilim Kurgu | 1993 | Yönetmen: Steven Spielberg"
    ),
    (
        "Jaws",
        "Bir sahil kasabasında köpekbalığı saldırıları başlayınca şerif ve iki uzman denize açılıp tehlikeyi durdurmaya çalışır.",
        "Gerilim / Macera | 1975 | Yönetmen: Steven Spielberg"
    ),
    (
        "Rocky",
        "Philadelphia'da yaşayan amatör boksör Rocky Balboa, dünya şampiyonuyla karşılaşma fırsatını hayatını değiştirmek için kullanır.",
        "Spor / Dram | 1976 | Yönetmen: John G. Avildsen"
    ),
    (
        "Whisky",
        "Uruguay'da küçük bir çorap fabrikası işleten Jacobo, kardeşinin ziyareti sırasında çalışan Marta'dan eşi rolü yapmasını ister.",
        "Dram / Komedi | 2004 | Yönetmen: Juan Pablo Rebella ve Pablo Stoll"
    )
]

def init_db():
    os.makedirs(DATA_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        conn.executescript(f.read())
    
    cursor = conn.cursor()
    mevcut_basliklar = {
        row[0] for row in cursor.execute("SELECT baslik FROM icerik")
    }
    eklenecek_filmler = [
        film for film in FILMLER if film[0] not in mevcut_basliklar
    ]

    if eklenecek_filmler:
        cursor.executemany(
            "INSERT INTO icerik (baslik, aciklama, bilgi) VALUES (?, ?, ?)",
            eklenecek_filmler
        )
        conn.commit()
        print(f"{len(eklenecek_filmler)} başlangıç filmi eklendi: {DB_PATH}")
    else:
        print(f"Başlangıç filmleri zaten mevcut ({len(FILMLER)} film).")
    conn.close()

if __name__ == "__main__":
    init_db()

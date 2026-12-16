document.addEventListener("DOMContentLoaded", () => {
    const filmListesiEl = document.getElementById("film-listesi");
    const aramaKutusuEl = document.getElementById("arama-kutusu");
    const filmAramaFormEl = document.getElementById("film-arama-form");
    const temizleBtnEl = document.getElementById("temizle-btn");
    const sonucSayaciEl = document.getElementById("sonuc-sayaci");
    const bosSonucEl = document.getElementById("bos-sonuc-mesaji");
    const filmEkleFormEl = document.getElementById("film-ekle-form");

    let tumFilmler = [];

    // XSS güvenliği için metin kaçış fonksiyonu
    function escapeHTML(metin) {
        const div = document.createElement("div");
        div.textContent = metin || "";
        return div.innerHTML;
    }

    // Kartları ekrana çizen yardımcı fonksiyon
    function kartlariRenderEt(liste) {
        if (!filmListesiEl) return;

        if (sonucSayaciEl) {
            sonucSayaciEl.textContent = `${liste.length} film gösteriliyor (Toplam: ${tumFilmler.length})`;
        }

        if (liste.length === 0) {
            filmListesiEl.innerHTML = "";
            if (bosSonucEl) bosSonucEl.classList.remove("hidden");
            return;
        }

        if (bosSonucEl) bosSonucEl.classList.add("hidden");

        filmListesiEl.innerHTML = liste.map((film) => `
            <article class="film-card">
                <div class="film-meta">${escapeHTML(film.bilgi)}</div>
                <h2 class="film-title">${escapeHTML(film.baslik)}</h2>
                <p class="film-desc">${escapeHTML(film.aciklama)}</p>
            </article>
        `).join("");
    }

    // Başlık, tür/yıl bilgisi ve özet alanlarında büyük/küçük harf duyarsız arama
    function filmleriFiltrele() {
        if (!aramaKutusuEl) return;
        const aranan = aramaKutusuEl.value.trim().toLocaleLowerCase("tr-TR");

        if (aranan === "") {
            kartlariRenderEt(tumFilmler);
            return;
        }

        const eslesenler = tumFilmler.filter((film) =>
            [film.baslik, film.bilgi, film.aciklama]
                .some((alan) => (alan || "").toLocaleLowerCase("tr-TR").includes(aranan))
        );
        kartlariRenderEt(eslesenler);
    }

    // İçerikler sayfası açıldığında API'den verileri bir kez çek
    if (filmListesiEl) {
        fetch("/api/icerikler")
            .then((res) => {
                if (!res.ok) throw new Error("API yanıt vermedi");
                return res.json();
            })
            .then((veri) => {
                tumFilmler = veri;
                kartlariRenderEt(tumFilmler);
            })
            .catch(() => {
                if (sonucSayaciEl) {
                    sonucSayaciEl.textContent = "Veriler yüklenirken bir hata oluştu.";
                }
            });
    }

    // Arama kutusuna yazdıkça anlık filtrele
    if (aramaKutusuEl) {
        aramaKutusuEl.addEventListener("input", filmleriFiltrele);
    }

    if (filmAramaFormEl) {
        filmAramaFormEl.addEventListener("submit", (e) => {
            e.preventDefault();
            filmleriFiltrele();
        });
    }

    // Temizle düğmesi
    if (temizleBtnEl && aramaKutusuEl) {
        temizleBtnEl.addEventListener("click", () => {
            aramaKutusuEl.value = "";
            kartlariRenderEt(tumFilmler);
            aramaKutusuEl.focus();
        });
    }

    // Hızlı arama ipucu butonları
    document.querySelectorAll(".tag-btn").forEach((btn) => {
        btn.addEventListener("click", () => {
            if (!aramaKutusuEl) return;
            aramaKutusuEl.value = btn.getAttribute("data-query") || "";
            filmleriFiltrele();
        });
    });

    // Ekle sayfası form gönderimi
    if (filmEkleFormEl) {
        const bildirimEl = document.getElementById("form-bildirim");

        filmEkleFormEl.addEventListener("submit", async (e) => {
            e.preventDefault();

            const baslik = document.getElementById("baslik").value.trim();
            const bilgi = document.getElementById("bilgi").value.trim();
            const aciklama = document.getElementById("aciklama").value.trim();

            if (!baslik) {
                bildirimEl.textContent = "Hata: Film başlığı boş bırakılamaz!";
                bildirimEl.className = "alert alert-error";
                document.getElementById("baslik").focus();
                return;
            }

            if (!aciklama) {
                bildirimEl.textContent = "Hata: Film açıklaması boş bırakılamaz!";
                bildirimEl.className = "alert alert-error";
                document.getElementById("aciklama").focus();
                return;
            }

            try {
                const yanit = await fetch("/api/icerikler", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ baslik, bilgi, aciklama })
                });

                const sonuc = await yanit.json();

                if (!yanit.ok) {
                    bildirimEl.textContent = sonuc.hata || "Kayıt sırasında hata oluştu.";
                    bildirimEl.className = "alert alert-error";
                    return;
                }

                bildirimEl.textContent = `"${sonuc.baslik}" başarıyla SQLite veritabanına kaydedildi!`;
                bildirimEl.className = "alert alert-success";
                filmEkleFormEl.reset();
            } catch (err) {
                bildirimEl.textContent = "Sunucuya bağlanılamadı. Lütfen Flask sunucusunun çalıştığından emin olun.";
                bildirimEl.className = "alert alert-error";
            }
        });
    }
});

import os
import sqlite3
from flask import Flask, render_template, request, jsonify
from seed import init_db

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "data", "site.db")
SCHEMA_PATH = os.path.join(BASE_DIR, "schema.sql")


def get_db_connection():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def ensure_db():
    conn = get_db_connection()
    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()


init_db()


# --- HTML SAYFA ROTALARI ---

@app.route("/")
def index():
    ensure_db()
    conn = get_db_connection()
    toplam_film = conn.execute("SELECT COUNT(*) FROM icerik").fetchone()[0]
    son_filmler = conn.execute(
        "SELECT * FROM icerik ORDER BY id DESC LIMIT 3"
    ).fetchall()
    conn.close()
    return render_template(
        "index.html",
        aktif_sayfa="anasayfa",
        toplam_film=toplam_film,
        son_filmler=son_filmler
    )


@app.route("/icerikler")
def icerikler():
    ensure_db()
    return render_template("icerikler.html", aktif_sayfa="icerikler")


@app.route("/ekle")
def ekle():
    ensure_db()
    return render_template("ekle.html", aktif_sayfa="ekle")


@app.route("/hakkinda")
def hakkinda():
    ensure_db()
    conn = get_db_connection()
    toplam_film = conn.execute("SELECT COUNT(*) FROM icerik").fetchone()[0]
    conn.close()
    return render_template(
        "hakkinda.html",
        aktif_sayfa="hakkinda",
        toplam_film=toplam_film
    )


# --- REST API UÇLARI ---

@app.route("/api/icerikler", methods=["GET"])
def api_get_icerikler():
    ensure_db()
    conn = get_db_connection()
    rows = conn.execute(
        "SELECT id, baslik, aciklama, bilgi, olusturma FROM icerik ORDER BY id DESC"
    ).fetchall()
    conn.close()
    veri = [dict(row) for row in rows]
    return jsonify(veri), 200


@app.route("/api/icerikler", methods=["POST"])
def api_post_icerikler():
    ensure_db()
    data = request.get_json(silent=True) or {}
    baslik = (data.get("baslik") or "").strip()
    aciklama = (data.get("aciklama") or "").strip()
    bilgi = (data.get("bilgi") or "").strip()

    if not baslik:
        return jsonify({"hata": "Film başlığı boş bırakılamaz!"}), 400

    if not aciklama:
        return jsonify({"hata": "Film açıklaması/özeti boş bırakılamaz!"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO icerik (baslik, aciklama, bilgi) VALUES (?, ?, ?)",
        (baslik, aciklama, bilgi if bilgi else "Tür / Yıl Belirtilmedi")
    )
    conn.commit()
    yeni_id = cursor.lastrowid
    yeni_kayit = conn.execute(
        "SELECT id, baslik, aciklama, bilgi, olusturma FROM icerik WHERE id = ?",
        (yeni_id,)
    ).fetchone()
    conn.close()

    return jsonify(dict(yeni_kayit)), 201


if __name__ == "__main__":
    ensure_db()
    app.run(debug=True, host="0.0.0.0", port=5000)

# app.py — versi perbaikan menyeluruh
from flask import Flask, render_template, url_for
import os
import re
import logging
from pathlib import Path

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

app = Flask(__name__)

# Lokasi folder gambar (relatif ke root app)
IMAGE_FOLDER = Path(app.root_path) / "static" / "images"

# --- Utility: ekstrak angka dari nama file untuk sorting yang "logis" ---
def extract_numbers_from_filename(fname):
    """
    Kembalikan tuple angka yang muncul di filename (urutan kemunculan).
    Jika tidak ada angka, kembalikan tuple yang membuat file diletakkan di akhir.
    Contoh:
      "output_2_1.png" -> (2, 1)
      "output_10_7.png" -> (10, 7)
    """
    nums = re.findall(r'(\d+)', fname)
    if not nums:
        # return large value supaya file tanpa angka berada di akhir
        return (10**9,)
    return tuple(int(n) for n in nums)

def sorted_images_list(image_dir: Path):
    """Ambil dan sort semua file gambar di folder image_dir secara numerik-logis."""
    if not image_dir.exists():
        logging.warning(f"Image folder tidak ditemukan: {image_dir}")
        return []

    files = [
        f.name for f in image_dir.iterdir()
        if f.is_file() and f.suffix.lower() in {'.png', '.jpg', '.jpeg', '.svg', '.webp'}
    ]

    # sort berdasarkan tuple angka yang diekstrak, lalu fallback ke nama file
    files_sorted = sorted(files, key=lambda name: (extract_numbers_from_filename(name), name.lower()))
    return files_sorted

@app.route("/")
def index():
    # Ambil daftar gambar secara terurut
    images = sorted_images_list(IMAGE_FOLDER)

    # Deskripsi setiap gambar (edit di sini kalau mau ganti)
    # Catatan: gunakan key sesuai nama file persis (case-insensitive dicocokkan)
    descriptions = {
        "Visualisasi1.png": "Visualisasi ini menggambarkan Kolom mana yang memiliki data kosong(Missing Value) terbanyak. Kolom dengan Missing Value terbanyak mungkin perlu diamputasi, dibuang atau dianalisis",
        "Visualisasi2.png": "Visualisasi tersebut menunjukkan perbandingan jumlah responden yang bekerja mandiri (Yes) dan yang tidak (No) melalui diagram batang yang menggambarkan distribusi data secara kategorikal dari hasil konversi nilai biner.",
        "Visualisasi3.png": "Visualisasi tersebut menggambarkan distribusi jumlah responden berdasarkan ukuran perusahaan tempat mereka bekerja, yang dikategorikan dari skala kecil (“1–5 karyawan”) hingga besar (“More than 1000”), menggunakan diagram batang horizontal untuk menunjukkan seberapa banyak responden berada di tiap kategori ukuran perusahaan.",
        "Visualisasi4.png": "Visualisasi tersebut menampilkan proporsi responden yang bekerja di perusahaan berbasis teknologi dan non-teknologi melalui diagram lingkaran berbentuk donat, sehingga memperlihatkan persentase perbandingan antara jawaban “Yes” dan “No” secara visual dan mudah dipahami.",
        "Visualisasi5.png": "Visualisasi tersebut memperlihatkan persentase responden berdasarkan apakah peran utama mereka di perusahaan berkaitan dengan bidang teknologi atau IT, menggunakan diagram lingkaran berwarna lembut yang menampilkan proporsi setiap kategori secara jelas dan estetis.",
        "Visualisasi6.png": "Visualisasi tersebut menunjukkan distribusi jawaban responden mengenai apakah perusahaan mereka menyediakan tunjangan kesehatan mental sebagai bagian dari jaminan kesehatan, menggunakan diagram batang horizontal yang menampilkan jumlah responden pada tiap kategori jawaban secara jelas dan informatif.",
        "Visualisasi7.png": "Visualisasi tersebut menggambarkan tingkat kesadaran responden terhadap ketersediaan layanan kesehatan mental yang disediakan oleh perusahaan mereka, melalui diagram batang horizontal yang memperlihatkan jumlah responden pada setiap kategori jawaban sehingga memudahkan analisis pemahaman karyawan terhadap fasilitas kesehatan mental di tempat kerja.",
        "Visualisasi8.png": "Visualisasi tersebut menampilkan jumlah responden berdasarkan ada atau tidaknya pembahasan formal mengenai kesehatan mental di tempat kerja, menggunakan grafik lollipop yang memperlihatkan setiap kategori jawaban secara jelas melalui garis dan titik ujung, sehingga memudahkan pembaca dalam melihat sejauh mana perusahaan aktif membahas isu kesehatan mental secara resmi.",
        "Visualisasi9.png": "Visualisasi tersebut menampilkan sebaran usia responden menggunakan violin plot, yang menggambarkan distribusi data secara menyeluruh termasuk kepadatan (density) pada rentang usia tertentu, sehingga dapat terlihat pola umum seperti rentang usia terbanyak dan variasi usia responden dalam survei.",
        "Visualisasi10.png": "Visualisasi tersebut menunjukkan sebaran jawaban responden mengenai kesediaan mereka untuk membicarakan masalah kesehatan fisik saat wawancara kerja, menggunakan strip plot yang menampilkan titik-titik individual agar terlihat variasi dan kepadatan jawaban pada setiap kategori secara jelas.",
        "Visualisasi11.png": "Visualisasi tersebut menggambarkan sebaran jawaban responden terkait apakah mereka saat ini memiliki gangguan kesehatan mental, menggunakan swarm plot yang menampilkan setiap titik individu agar distribusi dan kepadatan jawaban pada tiap kategori dapat terlihat secara detail dan informatif.",
        "Visualisasi12.png": "Visualisasi tersebut memperlihatkan sepuluh kondisi kesehatan mental yang paling sering didiagnosis pada responden, berdasarkan pengelompokan manual dari berbagai jawaban terbuka ke dalam kategori umum seperti Anxiety Disorder, Depression, ADHD, dan lain-lain. Diagram batang horizontal ini menampilkan frekuensi tiap kondisi secara jelas, sehingga memudahkan untuk melihat jenis gangguan mental yang paling dominan dialami oleh responden dalam dataset.",
        "Visualisasi13.png": "Visualisasi tersebut menunjukkan proporsi responden berdasarkan gender melalui diagram batang melingkar yang menampilkan jumlah dan persentase tiap kategori secara jelas dan menarik.",
        "Visualisasi14.png": "Visualisasi tersebut menampilkan jumlah responden berdasarkan negara asal melalui diagram batang horizontal bergradasi warna, dengan negara-negara berjumlah kecil digabung menjadi kategori “Other” agar distribusi partisipasi tiap negara dapat terlihat secara proporsional dan rapi.",
        "Visualisasi15.png": "Visualisasi tersebut menampilkan jumlah responden berdasarkan negara tempat mereka bekerja menggunakan lollipop chart horizontal, di mana setiap garis dan titik mewakili satu negara, sementara label persentase di ujung garis menunjukkan proporsi responden per negara secara jelas dan rapi.",
        "Visualisasi16.png": "Visualisasi tersebut menampilkan distribusi posisi pekerjaan responden menggunakan diagram batang horizontal, di mana setiap batang mewakili satu kategori posisi kerja dan panjangnya menunjukkan jumlah responden, sementara label di samping batang menampilkan persentasenya untuk memperjelas proporsi tiap kategori secara informatif."
    }

    # normalisasi descriptions agar case-insensitive
    descriptions_lower = {k.lower(): v for k, v in descriptions.items()}

    data = []
    missing_descriptions = []
    for img in images:
        desc = descriptions_lower.get(img.lower())
        if desc is None:
            desc = 'Deskripsi untuk visualisasi ini belum ditambahkan.'
            missing_descriptions.append(img)
        data.append({
            'filename': img,
            'description': desc
        })

    # Logging: beri tahu gambar apa yg belum ada deskripsinya
    if missing_descriptions:
        logging.info("Gambar tanpa deskripsi (tambahkan di dict 'descriptions' pada app.py):")
        for x in missing_descriptions:
            logging.info(f"  - {x}")

    return render_template("index.html", data=data)

if __name__ == "__main__":
    # sanity check: tampilkan path image folder di terminal
    logging.info(f"Looking for images in: {IMAGE_FOLDER}")
    app.run(debug=True)

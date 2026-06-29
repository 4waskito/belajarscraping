import csv
import requests
from bs4 import BeautifulSoup

# 1. Tentukan URL target
url = "http://books.toscrape.com/"

# 2. Kirim HTTP GET request
response = requests.get(url)

# Pastikan request sukses
if response.status_code == 200:
    # 3. Parsing HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # 4. Cari semua kontainer buku
    semua_buku = soup.find_all("article", class_="product_pod")

    # Siapkan list untuk menampung data
    data_buku = []

    # 5. Ekstraksi data dari setiap kontainer
    for buku in semua_buku:
        # Ambil judul dari atribut 'title' pada tag <a> di dalam <h3>
        judul = buku.h3.a["title"]

        # Ambil teks harga dari tag <p> dengan class 'price_color'
        harga = buku.find("p", class_="price_color").text

        # Bersihkan karakter aneh jika ada (misal simbol Euro £)
        harga_bersih = harga.replace("£", "£ ")

        # Masukkan ke dalam list berupa dictionary
        data_buku.append({"Judul": judul, "Harga": harga_bersih})

    # 6. Simpan data ke file CSV
    nama_file = "data_buku.csv"
    with open(
        nama_file, mode="w", newline="", encoding="utf-8"
    ) as file_csv:
        fieldnames = ["Judul", "Harga"]
        writer = csv.DictWriter(file_csv, fieldnames=fieldnames)

        # Tulis baris header (Judul, Harga)
        writer.writeheader()

        # Tulis semua data buku
        writer.writerows(data_buku)

    print(f"Selesai! Berhasil menyimpan {len(data_buku)} data ke {nama_file}")
else:
    print(f"Gagal mengakses website. Status code: {response.status_code}")
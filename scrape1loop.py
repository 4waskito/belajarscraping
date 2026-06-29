import csv
import time
import requests
from bs4 import BeautifulSoup

data_buku_all = []

# Tentukan rentang halaman yang ingin di-scrape (Contoh: Halaman 1 sampai 3)
jumlah_halaman = 3

print("Memulai proses scraping multi-halaman...")

for halaman in range(1, jumlah_halaman + 1):
    # URL dinamis menggunakan F-String
    url = f"http://books.toscrape.com/catalogue/page-{halaman}.html"
    print(f"Mengambil data dari: {url}")

    response = requests.get(url)

    if response.status_code == 200:
        soup = BeautifulSoup(response.text, "html.parser")
        semua_buku = soup.find_all("article", class_="product_pod")

        for buku in semua_buku:
            judul = buku.h3.a["title"]
            harga = buku.find("p", class_="price_color").text

            data_buku_all.append({"Judul": judul, "Harga": harga})

        # Sifat scraping yang baik: beri jeda waktu (delay) 1 detik antar request
        # agar tidak membebani server target (Etika Web Scraping)
        time.sleep(1)
    else:
        print(f"Halaman {halaman} tidak ditemukan atau error.")
        break

# Simpan semua data yang terkumpul dari banyak halaman ke CSV
nama_file_pagination = "data_buku_lengkap.csv"
with open(
    nama_file_pagination, mode="w", newline="", encoding="utf-8"
) as file_csv:
    fieldnames = ["Judul", "Harga"]
    writer = csv.DictWriter(file_csv, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(data_buku_all)

print(
    f"\nScraping Selesai! Total {len(data_buku_all)} buku dari {jumlah_halaman} halaman berhasil disimpan ke {nama_file_pagination}"
)
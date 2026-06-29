import requests
from bs4 import BeautifulSoup

# 1. Tentukan URL target
url = "https://quotes.toscrape.com/"

# 2. Siapkan KTP Palsu
ktp_palsu = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

print("Sedang mengirim request dengan KTP Palsu...")
response = requests.get(url, headers=ktp_palsu)

if response.status_code == 200:
    print("Koneksi Sukses! Mulai mengekstrak data beserta Tags...\n")
    
    soup = BeautifulSoup(response.text, "html.parser")
    daftar_quote = soup.find_all("div", class_="quote")
    
    for urutan, item in enumerate(daftar_quote, 1):
        # Ambil teks quote dan penulis
        isi_quote = item.find("span", class_="text").text
        penulis = item.find("small", class_="author").text
        
        # --- BARIS BARU UNTUK TANTANGAN ---
        # Mencari tag <meta> dengan class 'keywords', lalu mengambil atribut 'content'
        tags = item.find("meta", class_="keywords")["content"]
        # ----------------------------------
        
        # Cetak hasilnya ke layar terminal
        print(f"{urutan}. {isi_quote}")
        print(f"   — Oleh: {penulis}")
        print(f"   — Tags: {tags}\n") # Menampilkan tags yang berhasil diambil
        print("-" * 50) 

else:
    print(f"Gagal masuk ke website. Status error: {response.status_code}")
from curl_cffi import requests
from bs4 import BeautifulSoup

# Menggunakan salah satu target web yang biasanya sensitif terhadap script Python biasa
url = "https://www.sciencedirect.com/" 

print(f"Mencoba menembus {url}...")

headers = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
}

try:
    # Menggunakan impersonate="chrome110" (bisa spesifikasikan versi Chrome)
    response = requests.get(url, impersonate="chrome110", headers=headers, timeout=10)
    
    if response.status_code == 200:
        print("Sihir Berhasil! Berhasil masuk tanpa diblokir 403.")
        soup = BeautifulSoup(response.text, "html.parser")
        print(f"Judul Halaman: {soup.title.text.strip()}")
    else:
        print(f"Ditolak oleh server. Status Code: {response.status_code}")
        
except Exception as e:
    print(f"Terjadi error saat koneksi: {e}")
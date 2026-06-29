from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import time

url = "https://github.com/trending"

with sync_playwright() as p:
    print("🤖 Membuka Chrome rahasia...")
    
    # Kita jalankan headless=True (di latar belakang). 
    # Jika ingin melihat prosesnya secara langsung, ubah ke headless=False
    browser = p.chromium.launch(headless=True)
    
    # TRiK DUNIA NYATA: Membuat context dengan ukuran layar standar manusia (1280x800)
    # Ini penting karena bot biasanya tidak punya ukuran layar (0x0) dan mudah diblokir
    context = browser.new_context(
        viewport={"width": 1280, "height": 800},
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    )
    
    page = context.new_page()
    
    print(f"🌐 Menuju ke {url}...")
    page.goto(url)
    
    # TRIK DUNIA NYATA: Daripada menunggu seluruh jaringan internet selesai (networkidle),
    # kita tunggu sampai elemen spesifik dari daftar tren muncul di layar.
    # Di GitHub, setiap proyek dibungkus dalam tag <article>
    print("⏳ Menunggu konten dimuat oleh JavaScript...")
    page.wait_for_selector("article.Box-row")
    
    # Opsional: Beri jeda 1 detik agar memastikan semua teks termuat sempurna
    time.sleep(1)
    
    # Ambil HTML-nya
    html_konten = page.content()
    browser.close()

print("🔍 Membedah HTML menggunakan BeautifulSoup...")
soup = BeautifulSoup(html_konten, "html.parser")

# Mencari semua kontainer proyek (di GitHub menggunakan <article class="Box-row">)
daftar_proyek = soup.find_all("article", class_="Box-row")

print(f"\n🚀 BERHASIL MENDAPATKAN {len(daftar_proyek)} PROYEK TRENDING HARI INI:\n")

for urutan, proyek in enumerate(daftar_proyek, 1):
    # 1. Mengambil Nama Proyek (ada di dalam tag h2 -> a)
    tag_judul = proyek.find("h2", class_="h3")
    nama_proyek = tag_judul.text.strip().replace("\n", "").replace(" ", "")
    
    # 2. Mengambil Deskripsi Proyek (ada di dalam tag p)
    tag_deskripsi = proyek.find("p", class_="col-9")
    # Karena kadang ada proyek yang tidak punya deskripsi, kita beri pengaman 'if'
    deskripsi = tag_deskripsi.text.strip() if tag_deskripsi else "Tidak ada deskripsi."
    
    # 3. Mengambil Jumlah Bintang / Stars (ada di dalam tag a dengan href yang mengandung 'stargazers')
    # Kita cari tag <a> yang punya ikon bintang di dalamnya
    tag_stars = proyek.find("a", href=lambda x: x and "/stargazers" in x)
    stars = tag_stars.text.strip() if tag_stars else "0"
    
    # Cetak hasil penyaringan data
    print(f"{urutan}. 🔥 Proyek: {nama_proyek}")
    print(f"   ⭐ Total Stars: {stars}")
    print(f"   📝 Deskripsi  : {deskripsi}")
    print("-" * 60)
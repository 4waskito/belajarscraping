import os
import json
import time
from playwright.sync_api import sync_playwright

def scrape_real_news():
    print("🚀 MEMULAI ROBOT TANGGUH: Menyusup ke TechCrunch...")
    
    TARGET_URL = "https://techcrunch.com/"
    hasil_scraping = []
    
    with sync_playwright() as p:
        # headless=False biar kamu bisa memantau pergerakannya
        browser = p.chromium.launch(headless=False) 
        page = browser.new_page()
        
        page.set_viewport_size({"width": 1280, "height": 800})
        
        print(f"🌐 Membuka: {TARGET_URL}")
        
        # --- FIX: Menggunakan domcontentloaded agar tidak terjebak iklan ---
        page.goto(TARGET_URL, wait_until="domcontentloaded")
        
        print("⏳ Menunggu 5 detik agar struktur halaman stabil...")
        page.wait_for_timeout(5000) # Jeda aman 5 detik bawaan playwright
        
        # --- TRIK 1: PENGHANCUR POP-UP COOKIE (Jika Ada) ---
        try:
            tombol_cookie = page.locator("button:has-text('Accept'), button:has-text('Agree'), #onetrust-accept-btn-handler")
            if tombol_cookie.is_visible(timeout=2000): # Cek cepat dalam 2 detik
                print("🍪 Pop-up Cookie terdeteksi! Mengklik 'Accept'...")
                tombol_cookie.click()
                page.wait_for_timeout(1000)
        except:
            print("🍃 Aman, tidak ada pop-up cookie yang menghalangi.")

        # --- TRIK 2: SCROLL PERLAHAN (Simulasi Roda Mouse) ---
        print("📜 Men-scroll halaman perlahan untuk memicu Lazy Loading...")
        for i in range(5):
            page.mouse.wheel(0, 1200)
            print(f"   > Scroll tahap {i+1}/5 selesai...")
            page.wait_for_timeout(2000) # Jeda 2 detik setiap scroll

        # --- TRIK 3: PURE PLAYWRIGHT SELECTOR ---
        print("🔍 Menghitung artikel yang berhasil dimuat di layar...")
        
        # Kita targetkan tag h2 dan h3 yang biasanya berisi judul berita TechCrunch
        elemen_judul = page.query_selector_all("h2, h3")
        
        print(f"📊 Menemukan {len(elemen_judul)} elemen teks potensial. Mulai memilah berita...")
        
        index_berita = 1
        for elemen in elemen_judul:
            try:
                judul = elemen.inner_text().strip()
                
                # Filter: Jika teks terlalu pendek atau isinya menu navigasi, abaikan!
                if len(judul) < 25 or "Sign Up" in judul or "Log In" in judul:
                    continue
                
                # Cari link artikelnya
                link = None
                tag_a = elemen.query_selector("a")
                if tag_a:
                    link = tag_a.get_attribute("href")
                else:
                    link = elemen.get_attribute("href")
                
                # Jika tidak ada link atau linknya internal (bukan berita luar), skip
                if not link or not link.startswith("http"):
                    continue
                
                hasil_scraping.append({
                    "id_berita": index_berita,
                    "judul": judul,
                    "link": link,
                    "deskripsi": "Klik link untuk membaca artikel lengkap langsung di TechCrunch.",
                    "waktu": "Terbaru"
                })
                index_berita += 1
                
            except Exception as e:
                continue
                
        browser.close()
        
    # --- SIMPAN DATA ---
    folder_sekarang = os.path.dirname(os.path.abspath(__file__))
    nama_file_json = os.path.join(folder_sekarang, "data_berita.json")
    
    with open(nama_file_json, "w", encoding="utf-8") as f:
        json.dump(hasil_scraping, f, indent=4, ensure_ascii=False)
        
    print(f"✅ SELESAI! {len(hasil_scraping)} berita asli TechCrunch berhasil diamankan!")

if __name__ == "__main__":
    scrape_real_news()
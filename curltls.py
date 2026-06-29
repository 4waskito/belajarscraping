import requests as requests_biasa
from curl_cffi import requests as requests_sakti

url = "https://tls.peet.ws/api/clean"

# --- TES 1: MENGGUNAKAN REQUESTS BIASA ---
print("1. Mencoba dengan requests biasa...")
try:
    res_biasa = requests_biasa.get(url, timeout=5)
    # Kita lihat bagian 'user-agent' yang terdeteksi di sistem mereka
    data = res_biasa.json()
    print(f"   Terdeteksi sebagai: {data.get('header', {}).get('User-Agent')}")
except Exception as e:
    print(f"   Gagal/Diblokir: {e}")

print("-" * 50)

# --- TES 2: MENGGUNAKAN CURL_CFFI ---
print("2. Mencoba dengan curl_cffi (Impersonate Chrome)...")
try:
    res_sakti = requests_sakti.get(url, impersonate="chrome", timeout=5)
    data_sakti = res_sakti.json()
    print("   Sukses Menyamar!")
    print(f"   User-Agent Terbaca: {data_sakti.get('header', {}).get('user-agent')}")
    print(f"   Sistem Enkripsi (JA3): {data_sakti.get('ja3', {}).get('hash')}")
except Exception as e:
    print(f"   Gagal: {e}")
import os
from dotenv import load_dotenv

# Perintah untuk memuat isi file .env ke dalam memori komputer
load_dotenv()

# Mengambil data menggunakan os.environ.get
url_target = os.environ.get("TARGET_URL")
mode_debug = os.environ.get("DEBUG_MODE")

print("--- Menguji File .env ---")
print(f"URL yang dibaca dari .env  : {url_target}")
print(f"Mode Debug dari .env      : {mode_debug}")
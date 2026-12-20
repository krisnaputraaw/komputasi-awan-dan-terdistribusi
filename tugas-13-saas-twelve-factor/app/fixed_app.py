"""
Tugas 13 - Versi Perbaikan Aplikasi Sesuai Prinsip Twelve-Factor App

Perbaikan terhadap bad_app.py:
- Factor I (Codebase): Tidak ada kredensial atau path lokal yang hardcoded di kode.
- Factor II (Dependencies): Dependency dideklarasikan dengan versi terkunci di requirements.txt.
- Factor III (Config): Semua konfigurasi dibaca dari environment variable, fail-fast jika
  variabel wajib belum diisi, dan password database tidak dicetak ke output.
"""

import os
import sys
from urllib.parse import urlparse

import requests

REQUIRED_ENV_VARS = ("DATABASE_URL", "PAYMENT_API_KEY", "PAYMENT_API_URL")


def load_config():
    """Membaca konfigurasi dari environment variable dan memvalidasi variabel wajib."""
    missing = [var for var in REQUIRED_ENV_VARS if not os.getenv(var)]
    if missing:
        missing_str = ", ".join(missing)
        raise RuntimeError(
            f"Konfigurasi environment variable wajib belum diisi: {missing_str}. "
            "Lihat .env.example untuk panduan variabel yang dibutuhkan."
        )

    return {
        "database_url": os.environ["DATABASE_URL"],
        "payment_api_key": os.environ["PAYMENT_API_KEY"],
        "payment_api_url": os.environ["PAYMENT_API_URL"],
        "log_path": os.getenv("LOG_PATH"),
    }


def format_safe_db_info(database_url):
    """Menampilkan tujuan database tanpa membocorkan username dan password."""
    parsed = urlparse(database_url)
    host = parsed.hostname or "unknown-host"
    port = f":{parsed.port}" if parsed.port else ""
    db_name = parsed.path or ""
    return f"{parsed.scheme}://{host}{port}{db_name}"


def kirim_notifikasi_pembayaran(user_id, jumlah, config=None):
    """Kirim notifikasi ke payment gateway eksternal menggunakan konfigurasi dari env var."""
    cfg = config or load_config()
    response = requests.post(
        cfg["payment_api_url"],
        headers={"Authorization": f"Bearer {cfg['payment_api_key']}"},
        json={"user_id": user_id, "jumlah": jumlah},
        timeout=10,
    )
    return response.status_code


def catat_log(pesan, log_path=None):
    """Menulis log ke LOG_PATH jika diset, atau mencetak langsung ke stdout."""
    target_path = log_path if log_path is not None else os.getenv("LOG_PATH")
    if target_path:
        parent_dir = os.path.dirname(target_path)
        if parent_dir:
            os.makedirs(parent_dir, exist_ok=True)
        with open(target_path, "a", encoding="utf-8") as f:
            f.write(pesan + "\n")
    else:
        print(f"[LOG] {pesan}")


def main():
    try:
        config = load_config()
    except RuntimeError as err:
        print(f"[ERROR] {err}", file=sys.stderr)
        sys.exit(1)

    safe_db = format_safe_db_info(config["database_url"])
    print(f"Menghubungkan ke database: {safe_db}")
    catat_log("Aplikasi dimulai", log_path=config["log_path"])


if __name__ == "__main__":
    main()

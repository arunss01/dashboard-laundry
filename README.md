# Dashboard Zakkina Laundry Coin

Dashboard analisis transaksi laundry berbasis Streamlit. Folder ini sudah berisi data warehouse gabungan yang dibutuhkan aplikasi, sehingga dapat disimpan atau dibagikan sebagai satu folder.

## Menjalankan secara lokal

Pastikan Python 3.10 atau yang lebih baru sudah terpasang. Buka PowerShell di folder `dashboard_laundry`, lalu jalankan:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Perintah pembuatan `.venv` dan instalasi paket cukup dijalankan sekali. Setelah itu, dashboard dapat dibuka dengan perintah terakhir. Buka alamat lokal yang ditampilkan di terminal, biasanya `http://localhost:8501`.

## Isi folder

- `app.py` — aplikasi dashboard.
- `data/` — data warehouse gabungan Juli–September 2026 yang dibaca dashboard.
- `customer_picker/` — komponen pencarian customer.
- `.streamlit/` — pengaturan tampilan aplikasi.
- `pratinjau/` — gambar pratinjau desktop dan ponsel.
- `requirements.txt` — daftar paket Python yang diperlukan.

Jika data warehouse diperbarui, letakkan file pengganti dengan nama yang sama di folder `data/`.

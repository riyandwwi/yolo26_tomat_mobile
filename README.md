# 🍅 API Deteksi Tomat

API untuk mendeteksi tomat **matang**, **mentah**, dan **busuk** menggunakan YOLO.

---

## 📁 Struktur Folder

```
tomat-api/
├── main.py           ← Kode utama server
├── requirements.txt  ← Daftar library yang dibutuhkan
├── jalankan.bat      ← Klik 2x untuk jalankan (Windows)
├── README.md         ← Panduan ini
└── yolo tomatv2.pt   ← ⚠️ Letakkan model kamu di sini!
```

---

## 🚀 Cara Menjalankan

### Langkah 1 — Letakkan model
Salin file `yolo tomatv2.pt` ke folder `tomat-api/`

### Langkah 2 — Jalankan server
Klik 2x file **`jalankan.bat`**

Atau lewat terminal:
```bash
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### Langkah 3 — Test di browser
Buka: http://localhost:8000/docs

---

## 📡 Endpoint API

### GET `/`
Cek apakah server berjalan.

**Response:**
```json
{
  "status": "✅ Server berjalan!",
  "model": "yolo tomatv2.pt",
  "kelas": ["matang", "mentah", "busuk"]
}
```

---

### POST `/detect`
Kirim gambar untuk dideteksi.

**Input:** Form-data dengan field `file` berisi gambar (jpg/png)

**Response:**
```json
{
  "total_terdeteksi": 3,
  "ringkasan": {
    "matang": 2,
    "mentah": 1,
    "busuk": 0
  },
  "deteksi": [
    {
      "kelas": "matang",
      "keyakinan": 0.92,
      "bbox": { "x1": 120, "y1": 80, "x2": 300, "y2": 260 }
    }
  ]
}
```

---

## 🔍 Cara Test Tanpa Flutter

Buka **http://localhost:8000/docs** di browser.
Ini adalah halaman otomatis dari FastAPI untuk test endpoint langsung.

1. Klik `/detect`
2. Klik **Try it out**
3. Upload foto tomat
4. Klik **Execute**
5. Lihat hasilnya!

---

## 📱 IP untuk Flutter

Saat HP dan PC dalam WiFi yang sama, cari IP PC kamu:
```
Buka CMD → ketik: ipconfig
Cari: IPv4 Address → contoh: 192.168.1.5
```

Maka URL untuk Flutter: `http://192.168.1.5:8000/detect`

---

## ❗ Troubleshooting

| Masalah | Solusi |
|---------|--------|
| `Model not found` | Pastikan `yolo tomatv2.pt` ada di folder yang sama |
| `Port already in use` | Ganti port: `--port 8001` |
| HP tidak bisa akses | Pastikan HP & PC satu WiFi, cek firewall Windows |
| `pip not found` | Install Python dari python.org |

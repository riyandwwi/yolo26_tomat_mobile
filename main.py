import cv2
from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from ultralytics import YOLO
import numpy as np
import pathlib
import os

# ✅ FIX: model ditraining di Linux, dijalankan di Windows
pathlib.PosixPath = pathlib.WindowsPath

# ─────────────────────────────────────────
#  Setup aplikasi
# ─────────────────────────────────────────
app = FastAPI(
    title="API Deteksi Tomat",
    description="Deteksi tomat matang, mentah, dan busuk pakai YOLO",
    version="1.0.0"
)

# Izinkan akses dari mana saja (penting untuk Flutter)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─────────────────────────────────────────
#  Load model YOLO
# ─────────────────────────────────────────
MODEL_PATH = os.getenv("MODEL_PATH", "yolo tomatv2 .pt")  # ← sesuaikan nama file model kamu

print(f"[INFO] Memuat model: {MODEL_PATH}")
model = YOLO(MODEL_PATH)
print(f"[INFO] Kelas: {list(model.names.values())}")
print(f"[INFO] Model berhasil dimuat!")

# Confidence threshold (sama seperti --conf 0.5 di kode kamu)
CONF_THRESHOLD = float(os.getenv("CONF_THRESHOLD", "0.5"))

# ─────────────────────────────────────────
#  Endpoint cek server
# ─────────────────────────────────────────
@app.get("/")
def cek_server():
    return {
        "status": "✅ Server berjalan!",
        "model": MODEL_PATH,
        "kelas": list(model.names.values()),
        "conf_threshold": CONF_THRESHOLD
    }

# ─────────────────────────────────────────
#  Endpoint deteksi tomat
# ─────────────────────────────────────────
@app.post("/detect")
async def detect(file: UploadFile = File(...)):

    # 1. Baca gambar yang dikirim dari Flutter
    isi_file = await file.read()
    arr      = np.frombuffer(isi_file, np.uint8)
    frame    = cv2.imdecode(arr, cv2.IMREAD_COLOR)

    # Validasi gambar
    if frame is None:
        return {"error": "Gambar tidak valid, pastikan format JPG/PNG"}

    # 2. Jalankan deteksi YOLO
    results = model(frame, conf=CONF_THRESHOLD, verbose=False)

    # 3. Kumpulkan semua hasil deteksi
    deteksi = []
    for box in results[0].boxes:
        x1, y1, x2, y2 = box.xyxy[0].tolist()
        deteksi.append({
            "kelas"    : results[0].names[int(box.cls)],
            "keyakinan": round(float(box.conf), 2),
            "bbox": {
                "x1": round(x1), "y1": round(y1),
                "x2": round(x2), "y2": round(y2)
            }
        })

    # 4. Hitung ringkasan per kelas (otomatis dari nama kelas di model)
    ringkasan = {nama: 0 for nama in model.names.values()}
    for d in deteksi:
        kelas = d["kelas"]
        if kelas in ringkasan:
            ringkasan[kelas] += 1

    print(f"[INFO] Terdeteksi {len(deteksi)} objek: {ringkasan}")

    return {
        "total_terdeteksi": len(deteksi),
        "ringkasan"        : ringkasan,
        "conf_threshold"   : CONF_THRESHOLD,
        "deteksi"          : deteksi
    }
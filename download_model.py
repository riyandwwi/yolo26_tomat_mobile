import gdown
import os

MODEL_PATH = os.getenv("MODEL_PATH", "yolo tomat .pt")

if not os.path.exists(MODEL_PATH):
    print(f"[INFO] Downloading model: {MODEL_PATH}")
    gdown.download(
        id="1SrFv26MRL0f44L2hZS5tSqxFeHITR2yh",
        output=MODEL_PATH,
        quiet=False
    )
    print(f"[INFO] Model berhasil didownload!")
else:
    print(f"[INFO] Model sudah ada, skip download.")
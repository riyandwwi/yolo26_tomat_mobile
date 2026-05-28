@echo off
echo ========================================
echo    API Deteksi Tomat - Setup & Jalankan
echo ========================================
echo.

:: Cek apakah virtual environment sudah ada
IF NOT EXIST "venv" (
    echo [1/3] Membuat virtual environment...
    python -m venv venv
    echo Virtual environment berhasil dibuat!
    echo.
)

:: Aktifkan virtual environment
echo [2/3] Mengaktifkan virtual environment...
call venv\Scripts\activate

:: Install dependencies
echo [3/3] Menginstall dependencies...
pip install -r requirements.txt

echo.
echo ========================================
echo  Server siap! Buka browser ke:
echo  http://localhost:8000
echo  http://localhost:8000/docs  (untuk test)
echo ========================================
echo.

:: Jalankan server
uvicorn main:app --host 0.0.0.0 --port 8000 --reload

pause

# ⚡ Quick Start Guide

## 🏃 Jalankan Aplikasi Lokal (Cepat)

### Cara 1: Python Langsung
```bash
# Install dependencies
pip install -r requirements.txt

# Run aplikasi
python app.py

# Buka browser: http://localhost:5000
```

### Cara 2: Menggunakan Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

## 📋 Checklist Sebelum Deploy

- [ ] Install semua dependencies
- [ ] Test aplikasi lokal (`python app.py`)
- [ ] File model ada: `xgb_credit_risk.json` dan `dict_vectorizer.joblib`
- [ ] File `Procfile` dan `requirements.txt` ada
- [ ] Test prediksi dengan data dummy
- [ ] Test `/health` endpoint

## 🧪 Test Data Dummy

Berikut contoh data yang bisa digunakan untuk test:

```
Umur: 35
Penghasilan: 50000
Pengalaman Kerja: 5
Status Rumah: OWN
Riwayat Kredit: 8
Riwayat Default: N
Jumlah Pinjaman: 20000
Suku Bunga: 12.5
Pinjaman vs Penghasilan: 40
Tujuan: PERSONAL
Grade: B
```

## 🔗 Quick Links

- **Local**: http://localhost:5000
- **Health Check**: http://localhost:5000/health
- **Railway**: https://railway.app

## ⚙️ Configuration

### File Structure
```
webapp/
├── app.py                 ← Main application
├── requirements.txt       ← Dependencies
├── Procfile              ← Railway config
├── xgb_credit_risk.json  ← XGBoost model
├── dict_vectorizer.joblib ← Vectorizer
├── templates/            ← HTML files
└── static/              ← CSS files
```

## 🐛 Common Issues

### Import Error
```bash
# Install missing package
pip install <package-name>
pip install -r requirements.txt
```

### Model Error
- Pastikan file model ada di root directory
- Check apakah model ter-load di `/health` endpoint

### Port Already in Use
```bash
# Change port
python app.py
# atau set PORT environment variable
set PORT=5001  # Windows
export PORT=5001  # Mac/Linux
```

## ✨ Next Steps

1. Test aplikasi lokal
2. Test dengan data real
3. Push ke GitHub
4. Deploy ke Railway
5. Test production

---

**Ready to go! 🚀**

# Credit Risk Prediction Web Application

Aplikasi web untuk prediksi risiko kredit menggunakan model XGBoost Machine Learning.

## 🚀 Fitur

- **Form Input**: Input data nasabah lengkap
- **Risk Prediction**: Prediksi probabilitas default menggunakan XGBoost
- **Visual Risk Indicator**: Kategori risiko dengan indikator warna (Low/Medium/High)
- **Modern UI**: Tampilan modern dan profesional

## 📋 Requirements

- Python 3.11+
- Flask
- XGBoost
- scikit-learn
- numpy
- joblib

## 🛠️ Installation

### 1. Clone Repository

```bash
git clone <your-repo-url>
cd webapp
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Application

```bash
python app.py
```

Aplikasi akan berjalan di `http://localhost:5000`

## 📦 Deploy ke Railway

### Method 1: Deploy dari GitHub

1. Push repository ke GitHub
2. Masuk ke [Railway.app](https://railway.app)
3. Klik "New Project"
4. Pilih "Deploy from GitHub repo"
5. Pilih repository Anda
6. Railway akan otomatis detect dan deploy

### Method 2: Deploy menggunakan Railway CLI

```bash
# Install Railway CLI
npm i -g @railway/cli

# Login ke Railway
railway login

# Initialize project
railway init

# Deploy
railway up
```

## 🔧 Konfigurasi

### Environment Variables

Tidak ada environment variables yang diperlukan untuk aplikasi ini.

### Model Files

Pastikan file berikut ada di root directory:
- `xgb_credit_risk.json` - Model XGBoost
- `dict_vectorizer.joblib` - DictVectorizer untuk transformasi data

## 📊 Struktur Project

```
webapp/
├── app.py                 # Flask application
├── requirements.txt       # Python dependencies
├── Procfile              # Railway deployment config
├── runtime.txt          # Python version
├── xgb_credit_risk.json # XGBoost model
├── dict_vectorizer.joblib # DictVectorizer
├── templates/           # HTML templates
│   ├── index.html      # Form input
│   ├── result.html     # Hasil prediksi
│   └── error.html      # Error page
├── static/             # CSS & assets
│   └── style.css      # Styling
└── README.md          # Dokumentasi
```

## 📝 Input Features

### Informasi Pribadi
- **person_age**: Umur nasabah (18-100)
- **person_income**: Penghasilan tahunan (USD)
- **person_emp_length**: Pengalaman kerja (tahun)
- **person_home_ownership**: Status kepemilikan rumah
- **cb_person_cred_hist_length**: Panjang riwayat kredit (tahun)
- **cb_person_default_on_file**: Riwayat default (Y/N)

### Informasi Pinjaman
- **loan_amnt**: Jumlah pinjaman (USD)
- **loan_int_rate**: Suku bunga (%)
- **loan_percent_income**: Persentase pinjaman terhadap penghasilan
- **loan_intent**: Tujuan pinjaman
- **loan_grade**: Grade pinjaman (A-G)

## 🎯 Output

### Risk Categories
- **Low** (< 30%): Risiko rendah, hijau
- **Medium** (30-70%): Risiko sedang, kuning
- **High** (> 70%): Risiko tinggi, merah

### Metrics
- **Probability of Default**: Persentase kemungkinan default
- **Risk Score**: Skor risiko (0-1)

## 🔍 Testing

### Health Check

```bash
curl http://localhost:5000/health
```

Response:
```json
{
  "status": "healthy",
  "model_loaded": true,
  "vectorizer_loaded": true
}
```

## 📱 Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## 📄 License

MIT License

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first.

## 📧 Contact

Untuk pertanyaan atau support, silakan hubungi administrator.

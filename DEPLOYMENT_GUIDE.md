# 🚀 Panduan Deploy ke Railway

## Metode 1: Deploy dari GitHub (Recommended)

### Step 1: Persiapan Repository
```bash
# Pastikan semua file sudah ada
ls -la

# Pastikan ada file-file berikut:
# - app.py
# - requirements.txt
# - Procfile
# - runtime.txt
# - xgb_credit_risk.json
# - dict_vectorizer.joblib
```

### Step 2: Push ke GitHub
```bash
# Initialize git (jika belum)
git init
git add .
git commit -m "Initial commit - Credit Risk Prediction App"

# Buat repository baru di GitHub, lalu push
git remote add origin https://github.com/username/webapp.git
git push -u origin main
```

### Step 3: Deploy di Railway
1. Buka [https://railway.app](https://railway.app)
2. Login dengan GitHub
3. Klik **"New Project"**
4. Pilih **"Deploy from GitHub repo"**
5. Pilih repository Anda
6. Railway akan otomatis:
   - Detect Python project
   - Install dependencies dari `requirements.txt`
   - Run `gunicorn app:app` dari Procfile
7. Tunggu sampai deploy selesai (~2-5 menit)
8. Aplikasi akan otomatis tersedia di URL Railway

## Metode 2: Deploy via Railway CLI

### Step 1: Install Railway CLI
```bash
# Windows (via npm)
npm install -g @railway/cli

# atau via Chocolatey
choco install railway-cli

# Mac/Linux
npm install -g @railway/cli
```

### Step 2: Login & Initialize
```bash
# Login ke Railway
railway login

# Initialize project
railway init

# Pilih "Create New Project"
# Pilih "Empty Project"
```

### Step 3: Deploy
```bash
# Deploy aplikasi
railway up

# Atau dengan specific service
railway deploy
```

## Metode 3: Railway Web Interface

### Manual Deploy
1. Buka [railway.app](https://railway.app)
2. Klik **"New Project"**
3. Pilih **"Empty Project"**
4. Pilih **"Settings"** → **"Deployments"**
5. Upload ZIP file project Anda
6. Railway akan otomatis deploy

## ✅ Verifikasi Deployment

Setelah deploy selesai, test aplikasi:

```bash
# Health check
curl https://your-app-name.railway.app/health

# Response yang diharapkan:
# {"status": "healthy", "model_loaded": true, "vectorizer_loaded": true}
```

## 🔧 Konfigurasi Tambahan

### Set Environment Variables (Opsional)
Jika diperlukan environment variables:
1. Railway Dashboard → Your Project → Variables
2. Add variables seperti:
   - `FLASK_ENV=production`
   - `PORT=5000`

### Custom Domain
1. Railway Dashboard → Settings → Domains
2. Add custom domain
3. Update DNS records sesuai instruksi Railway

## 🐛 Troubleshooting

### Issue: Model tidak ter-load
**Solusi**: Pastikan file `.joblib` dan `.json` ada di root directory

### Issue: Port binding error
**Solusi**: Railway menggunakan dynamic port, pastikan:
```python
port = int(os.environ.get('PORT', 5000))
app.run(host='0.0.0.0', port=port)
```

### Issue: Dependencies tidak ter-install
**Solusi**: Periksa `requirements.txt` format, pastikan tidak ada typo

### Issue: Aplikasi berjalan tetapi error 500
**Solusi**: 
1. Check logs di Railway Dashboard
2. Pastikan model file size tidak terlalu besar
3. Pastikan semua dependencies ter-install

## 📊 Monitoring

### View Logs
```bash
railway logs
```

### Check Status
```bash
railway status
```

## 🔄 Update Deployment

### Via Git
```bash
# Edit files
git add .
git commit -m "Update app"
git push origin main
# Railway akan otomatis redeploy
```

### Via CLI
```bash
railway up
```

## 💡 Tips

1. **File Size**: Pastikan model file tidak terlalu besar (>100MB bisa bermasalah)
2. **Timeout**: Railway memiliki timeout default, pastikan predict cepat (<30s)
3. **Cold Start**: First request setelah idle mungkin lambat
4. **Memory**: Monitor memory usage di Railway dashboard

## 📞 Support

Jika ada masalah:
1. Check Railway logs
2. Test lokal terlebih dahulu
3. Railway documentation: https://docs.railway.app

---

**Happy Deploying! 🚀**

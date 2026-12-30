# RHSMM içerik sitesi

RHSMM için siyah-mor-beyaz tasarımlı, mobil uyumlu 30 makalelik içerik sitesi.

## GitHub Pages kurulumu
1. Bu paketin içindeki tüm dosya ve klasörleri `rhsmm-site` deposunun `main` dalının kök dizinine yükleyin. `index.html` kökte bulunmalı.
2. GitHub deposunda **Settings → Pages** bölümünü açın.
3. **Build and deployment → Deploy from a branch** seçin. Branch: `main`, folder: `/ (root)`, ardından **Save**.
4. Site adresi: https://yusufaslan1934-sys.github.io/rhsmm-site/
5. **Settings → Actions → General → Workflow permissions** bölümünde workflow'ların yazma izni gerekiyorsa **Read and write permissions** seçin.
6. **Actions** sekmesinden **Daily article publishing → Run workflow** ile ilk yayını hemen başlatabilirsiniz. Otomatik zamanlama her gün 09:00 Türkiye saatinde çalışır.

## Günlük yayın sistemi
İlk makale 28 Aralık 2026 tarihinde yayına girer. Sonraki günlerde her gün bir makale daha arşive eklenir. Zamanlama `data/published.json` dosyasını günceller; makale metinleri değiştirilmez. Başlangıç tarihini değiştirmek için `.github/workflows/daily-publish.yml` içindeki `START_DATE` değerini ve `data/published.json` içindeki `start_date` değerini birlikte güncelleyin.

## Google Sites'e ekleme
Google Sites'te **Ekle → Yerleştir → URL** yolunu izleyip yukarıdaki GitHub Pages adresini girin. Gömülü içerik alanını sayfa genişliğine ve yüksekliğine göre büyütün.

## Dosya yapısı
- `index.html`: ana sayfa ve makale arşivi
- `style.css`: https://rhsmm.com tasarımı
- `script.js`: arama ve yayınlanan makaleleri listeleme
- `articles/`: 30 ayrı makale sayfası
- `data/published.json`: yayın durumu
- `scripts/publish_daily.py`: günlük yayın listesi üreticisi
- `.github/workflows/daily-publish.yml`: günlük otomasyon

Not: GitHub Pages etkinleştirilmeden site adresi açılmaz. İlk otomatik yayın için Actions iş akışını bir kez manuel çalıştırın.

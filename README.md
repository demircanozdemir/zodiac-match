# Astro-Match

Burçlar arasındaki örnek uyum puanlarını incelemek için hazırlanmış etkileşimli bir Streamlit uygulaması. Uygulama sentetik kullanıcı verileri üretir; gerçek kişilere ait veri kullanmaz.

## Özellikler

- İki kişinin uyumunu doğum tarihleriyle veya doğrudan burç seçerek hesaplama
- Uyum skoru, kısa yorum ve ilk burç için en uyumlu üç burç önerisi
- Element filtresiyle sentetik veri setini inceleme ve istatistikleri görüntüleme
- Burçların yedi sayısal özelliğe dayalı 12×12 uyum matrisi:
  - Günlük okuma süresi ve ilgi skoru
  - Haftalık spor süresi ve uyku süresi
  - Aylık sosyal etkinlik sayısı
  - Stres ve yaratıcılık skorları
- Seed ve kayıt sayısını uygulamanın kenar çubuğundan ayarlama

> Uygulamadaki veriler ve burç profilleri demo amacıyla sentetik olarak üretilir. Uyum skorları bilimsel ölçüm veya kişisel ilişki tavsiyesi değildir.

## Kurulum ve çalıştırma

Python yüklü bir Windows ortamında proje dizininde PowerShell açıp aşağıdaki komutları çalıştırın:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

Streamlit başladıktan sonra uygulama genellikle `http://localhost:8501` adresinde açılır.

## Veri ayarları

Varsayılan seed `42`, örnek kayıt sayısı `100000`'dir. Kenar çubuğundaki **Veri Ayarları** formundan seed ve kayıt sayısını değiştirebilirsiniz. Kayıt sayısı 120 ile 1.000.000 arasında olmalıdır; **Kaydet** düğmesi yeni veri setini üretir.

## Proje dosyaları

- `app.py` — Streamlit uygulaması ve veri üretimi
- `requirements.txt` — Python bağımlılıkları
- `icons/` — Favicon ve burç simgeleri
- `docs/` — Proje ve bağımlılıklarla ilgili ek bilgiler

Detaylar için [Proje Hakkında](docs/PROJE_HAKKINDA.md) ve [Bağımlılıklar](docs/BAĞIMLILIKLAR.md) belgelerine bakabilirsiniz.

# Proje Bağımlılıkları

Uygulama Streamlit arayüzüyle çalışır; verileri NumPy ve Pandas ile üretip analiz eder. Burç uyum matrisini renklendirmek için Pandas Styler'ın kullandığı Jinja2 ve Matplotlib de gereklidir.

| Paket | Kullanım amacı |
| --- | --- |
| `streamlit` | Web arayüzü, sekmeler ve etkileşimli bileşenler |
| `numpy>=2.0.2` | Sayısal işlemler, örnek veri üretimi ve uyum matrisi |
| `pandas` | Veri seti hazırlama, filtreleme ve istatistikler |
| `jinja2>=3.1.6` | Pandas Styler ile biçimlendirilmiş matris oluşturma |
| `matplotlib>=3.9` | Matris hücrelerindeki renk gradyanlarını hesaplama |

Bağımlılıkların kurulum listesi proje kökündeki `requirements.txt` dosyasıdır. Buradaki sürüm koşulları gereken alt sınırları belirtir; tam sürümler sabitlenmemiştir.

## Kurulum ve çalıştırma

Komutları proje kök dizininde çalıştırın:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```
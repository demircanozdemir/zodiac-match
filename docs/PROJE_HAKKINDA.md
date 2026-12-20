# Astroloji ve Burç Uyumu Veri Analizi

Bu proje, burçlar arasındaki örnek uyum puanlarını etkileşimli bir Streamlit uygulamasında incelemek için hazırlanmıştır. Kullanıcı iki kişinin uyumunu hesaplayabilir, sentetik kullanıcı verilerinin özetlerini görüntüleyebilir ve tüm burç çiftlerinin puanlarını karşılaştırabilir.

## Uygulama bölümleri

- **Burç Uyumu Hesapla:** İki doğum tarihi girerek veya iki burç seçerek eşleşme puanını, burçların element ve niteliklerini, kısa bir yorumu ve ilk burç için en uyumlu üç burcu gösterir.
- **Veri Seti ve İstatistikler:** Üretilen sentetik kayıtlar üzerinde element filtresi uygular; yedi sayısal özelliğin element bazlı özetlerini ve burç dağılımını gösterir.
- **12×12 Uyum Matrisi:** Burçlara ait sentetik kayıtların yedi özelliğe ait ortalama profillerini karşılaştırır; profil benzerliğinden her çift için uyum puanı üretir ve burçların genel ortalama uyumunu sıralar.

## Veri ve puanlama hakkında

Kullanıcı kayıtları sabit bir rastgele tohumla üretilir ve gerçek kişilere ait veri içermez. Her kayıtta günlük okuma süresi, ilgi skoru, haftalık spor süresi, uyku süresi, aylık sosyal etkinlik sayısı, stres ve yaratıcılık skorları bulunur. Bu yedi sayısal özellik burçlara göre belirlenen örnek ortalamalar çevresinde düşük varyansla üretildiği için aynı burca sahip kayıtların profilleri birbirine yakın olur. Uygulama özellikleri burç bazında ortalar, her birini ölçüm aralığına göre normalize eder ve ortalama mutlak farkı benzerlik puanına dönüştürür. Bu varsayımlar yalnızca demo içindir; sonuçlar bilimsel ölçüm veya kişisel ilişki tavsiyesi değildir.

Seed ve kayıt sayısı kenar çubuğundaki **Veri Ayarları** formundan değiştirilebilir. **Kaydet** seçildiğinde yeni ayarlar veri üretim fonksiyonuna iletilir; farklı seed veya kayıt sayısı yeni bir veri seti oluşturur. Kayıt sayısı 120 ile 1.000.000 arasında sınırlandırılmıştır.

## Çalıştırma

Kurulum ve başlatma adımları için [Bağımlılıklar](BAĞIMLILIKLAR.md) belgesine bakın. Uygulama kodu proje kökündeki `app.py` dosyasındadır.
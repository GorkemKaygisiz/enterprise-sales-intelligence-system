# Enterprise Sales Intelligence System

## PROJENİN AMACI
* Bu projenin amacı bir şirketin finansal verilerinin esnek bir şekilde incelenmesi, aylık satış miktarına göre en iyi satış yapılan şehirler ve az getiri sağlayan şehirlerin gözlemlenmesi, risk altında olan şehirler için gerekli aksiyonların alınması ve tüm bu sürecin dağınık verilerden arındırılarak tam otomatik bir **karar destek sistemine** dönüştürülmesidir.

## 🛠️ Mimari Yapı ve Teknik Süreç
* Bu projede tüm kodlar tek bir Python dosyasına yığılmamıştır, aksine **modüler programlama** kullanılmıştır.
* Modüler programlama projede hızlı debugging ve reusability sağlar.
```
📁 enterprise_sales_intelligence_system/
│
├── 🧠 main.ipynb 
│   Tüm modüllerin sırasıyla çağrıldığı ve veri akışının tek bir merkezden yönetildiği ana dosyadır.
│
├── 🏭 data_generator.py (Veri Simülasyonu)
│   Bu kısımda city, product ve month list bilinçli olarak hazırlanmış ve 1500 satırlık satış verisi (NaN ve outlier dahil) oluşturulmuştur.
│
├── 🧹 preprocessing.py 
│   Veri setindeki eksik veriler doldurulmuş, istenmeyen outlier değerler veri setinden atılmış ve şirketin karar verme aşamasında önemli rol oynayacak yeni sütunlar veri setine eklenmiştir.
│
├── ⚙️ analytics.py 
│   Sistemi yormayan Numpy vektörel operasyonlarıyla normalizasyon yapılmış ve Pandas ile gruplandırma işlemleri tamamlanmıştır.
│
└── 📊 reporting.py 
    İşlenmiş veriyi yöneticiye temiz bir rapor halinde sunmak için fonksiyon hazırlanmış ve hata yönetimi yapılmıştır.

```

## 🧹 Veri Temizleme ve Ön İşleme
* Amount sütununda eksik veriler vardı. Bu değerleri silmek yerine `ortalama amount` ile doldurduk. Veri kaybını önlemek için silmedik.
* Veri setinde bulunan `outlier veriler (uç değerler)` analizi bozabileceğinden ve yöneticiyi karar almada yanlış yönlendirebileceğinden dolayı silinmiştir. 
* City sütunundaki şehir isimleri sorgularken kolaylık sağlaması açısından standartlaştırılmış ve tüm harfleri büyük hale getirilmiştir.
* Veri setine eklenen sütunlar ile **feature engineering** yapılmış, yöneticinin doğru kararı almasını sağlayacak KDV'li tutar ve satış kategorisi özellikleri eklenmiştir.

## 💡 SONUÇ VE DEĞERLENDİRME
* Günümüzde bu sistem birçok büyük mağazanın ayrı şehirlerdeki şubelerini yönetmesini ve gelir gider dengesine göre aksiyon almasını sağlamaktadır. 
* Geliştirilen risk durumu sistemi ile belirli miktarın altında kalan bölgeler otomatik olarak saptanır ve yöneticiye bildirilir.
* Tüm analiz süreçleri ortadan kaldırılarak tek tıkla okunabilir bir Excel dosyasına dönüştürülür.
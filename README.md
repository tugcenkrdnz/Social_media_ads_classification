# 📱 Sosyal Medya Reklam Dönüşüm Tahmini (KNN)

Bu proje, bir şirketin sosyal medya reklamlarına tıklayan kullanıcıların yaş ve maaş verilerini analiz ederek, ürünü satın alma ihtimallerini tahmin eden bir **Makine Öğrenmesi** çalışmasıdır.

## 🎯 Projenin Amacı
Reklam bütçesini verimli kullanmak adına, "potansiyel alıcı" profiline uyan kişileri önceden tespit ederek hedefli pazarlama stratejileri geliştirmek.

## 🧠 Teknik Detaylar
- **Algoritma:** K-Nearest Neighbors (K-En Yakın Komşu) kullanılmıştır.
- **Ölçeklendirme:** Yaş ve Maaş birimleri arasındaki büyük farkı dengelemek için `StandardScaler` uygulanmıştır.
- **Paketleme:** Model ve Scaler nesneleri, uygulama aşamasında tutarlılık sağlaması için `joblib` ile tek bir paket (`.pkl`) haline getirilmiştir.



## 🛠️ Kullanılan Teknolojiler
- **Python:** Veri bilimi dili.
- **Scikit-Learn:** Model eğitimi ve veri ön işleme.
- **Joblib:** Model paketleme ve saklama.
- **Streamlit:** Tahminlerin anlık yapıldığı web arayüzü.

## 🚀 Çalıştırma
1. `pip install -r requirements.txt`
2. `streamlit run app.py`
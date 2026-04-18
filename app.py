import streamlit as st
import joblib

st.title("🎯 Reklam Dönüşüm Analizi")

# 1. Paketi Yükle (Model + Scaler)
p = joblib.load('sosyal_medya_paketi.pkl')
model, scaler = p['model'], p['scaler']

# 2. Kullanıcı Girişleri
age = st.slider("Müşteri Yaşı", 18, 70, 30)
salary = st.number_input("Yıllık Gelir ($)", 10000, 200000, 50000)

if st.button("ANALİZ ET"):
    # 3. Tahmin ve Olasılık (Tek satırda veri işleme)
    data = scaler.transform([[age, salary]])
    prob = model.predict_proba(data)[0][1]
    
    # 4. Sonuç Gösterimi
    st.divider()
    if prob > 0.5:
        st.success(f"✅ **SATIN ALIR** (Potansiyel: %{prob*100:.1f})")
    else:
        st.warning(f"❌ **SATIN ALMAZ** (Potansiyel: %{prob*100:.1f})")
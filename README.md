# 🚗 İkinci El Araç Fiyat Tahmini (Veri Madenciliği Projesi)

Bu proje, ikinci el araçlara ait özellikler (yaş, kilometre, yakıt tipi, vites, satıcı tipi ve sıfır fiyatı) kullanılarak piyasa satış değerinin makine öğrenmesi algoritmalarıyla tahmin edilmesini amaçlayan uçtan uca bir veri madenciliği uygulamasıdır.

## 🎯 Projenin Amacı
- Gerçek dünya verileri üzerinde veri temizleme ve ön işleme adımlarını uygulamak.
- Farklı regresyon algoritmalarını karşılaştırarak en yüksek başarı oranına sahip modeli belirlemek.
- Eğitilen modeli **Streamlit** aracılığıyla kullanıcı dostu bir web arayüzünde canlı olarak sunmak.

## 📊 Veri Seti Hakkında
Projede Kaggle üzerinden alınan **Vehicle Dataset from Cardekho** (`car data.csv`) veri seti kullanılmıştır.
- `data/car_data.csv` dosyasını Kaggle'dan indirip `data` klasörü içerisine koyunuz.

## ⚙️ Kullanılan Yöntemler ve Teknolojiler
- **Programlama Dili:** Python
- **Veri İşleme:** Pandas, NumPy
- **Makine Öğrenmesi:** Scikit-learn (Linear Regression, Decision Tree, Random Forest)
- **Arayüz (Deployment):** Streamlit
- **Model Kaydı:** Joblib

## 📈 Model Karşılaştırma Sonuçları

| Model | R² Skoru | MAE | RMSE |
| :--- | :---: | :---: | :---: |
| Linear Regression | *0.XX* | *X.XX* | *X.XX* |
| Decision Tree | *0.XX* | *X.XX* | *X.XX* |
| **Random Forest** *(Seçilen)* | ***0.XX*** | ***X.XX*** | ***X.XX*** |

*(Not: `python train_model.py` çalıştırıldığında elde edilen gerçek sonuçları yukarıdaki tabloya yazınız.)*

## 🚀 Kurulum ve Çalıştırma

```bash
git clone https://github.com/EmreBakar/arac-fiyat-tahmini.git
cd arac-fiyat-tahmini
pip install -r requirements.txt
python train_model.py
streamlit run app.py
```

## 📁 Proje Klasör Yapısı
```text
arac-fiyat-tahmini/
├── data/
│   └── car_data.csv       # Veri seti (Kaggle'dan indirilip eklenecek)
├── train_model.py         # Veri ön işleme ve model eğitim kodu
├── app.py                 # Streamlit web arayüzü
├── requirements.txt       # Gerekli kütüphaneler
└── README.md              # Proje dokümantasyonu
```

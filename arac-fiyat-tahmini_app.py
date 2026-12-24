import streamlit as st
import pandas as pd
import joblib

st.title("🚗 İkinci El Araç Fiyat Tahmini")
st.write("Araç özelliklerini girerek tahmini piyasa değerini öğrenin.")

model = joblib.load('model.pkl')
model_columns = joblib.load('model_columns.pkl')

present_price = st.number_input("Sıfır Fiyatı (Birim / Lakh)", min_value=0.5, value=8.0)
kms_driven = st.number_input("Kilometre", min_value=0, value=30000)
owner = st.selectbox("Kaçıncı Sahibi?", [0, 1, 2, 3])
car_age = st.slider("Araç Yaşı", 0, 25, 5)
fuel_type = st.selectbox("Yakıt Tipi", ["Petrol", "Diesel", "CNG"])
seller_type = st.selectbox("Satıcı Tipi", ["Dealer", "Individual"])
transmission = st.selectbox("Vites Tipi", ["Manual", "Automatic"])

if st.button("Fiyatı Tahmin Et"):
    input_data = pd.DataFrame(columns=model_columns)
    input_data.loc[0] = 0
    
    input_data['Present_Price'] = present_price
    input_data['Kms_Driven'] = kms_driven
    input_data['Owner'] = owner
    input_data['Car_Age'] = car_age
    
    if fuel_type == "Diesel" and 'Fuel_Type_Diesel' in input_data.columns:
        input_data['Fuel_Type_Diesel'] = 1
    elif fuel_type == "Petrol" and 'Fuel_Type_Petrol' in input_data.columns:
        input_data['Fuel_Type_Petrol'] = 1
    if seller_type == "Individual" and 'Seller_Type_Individual' in input_data.columns:
        input_data['Seller_Type_Individual'] = 1
    if transmission == "Manual" and 'Transmission_Manual' in input_data.columns:
        input_data['Transmission_Manual'] = 1
        
    prediction = model.predict(input_data)[0]
    st.success(f"Tahmini Satış Fiyatı: {prediction:.2f} birim")

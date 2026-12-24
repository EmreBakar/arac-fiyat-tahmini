import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# 1. Veriyi Yukle
df = pd.read_csv('data/car_data.csv')

# 2. Veri On Isleme & Ozellik Muhendisligi
df['Car_Age'] = 2026 - df['Year']
df = df.drop(['Car_Name', 'Year'], axis=1)

# Kategorik verileri sayisal hale getir (One-Hot Encoding)
df = pd.get_dummies(df, drop_first=True)

X = df.drop('Selling_Price', axis=1)
y = df['Selling_Price']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Modelleri Karsilastir
models = {
    "Linear Regression": LinearRegression(),
    "Decision Tree": DecisionTreeRegressor(random_state=42),
    "Random Forest": RandomForestRegressor(n_estimators=100, random_state=42)
}

best_model = None
best_r2 = -np.inf

print("--- Model Karsilastirma Sonuclari ---")
for name, model in models.items():
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    r2 = r2_score(y_test, preds)
    mae = mean_absolute_error(y_test, preds)
    rmse = np.sqrt(mean_squared_error(y_test, preds))
    print(f"{name} -> R2: {r2:.4f} | MAE: {mae:.2f} | RMSE: {rmse:.2f}")
    
    if r2 > best_r2:
        best_r2 = r2
        best_model = model

# 4. En Iyi Modeli ve Sutun Isimlerini Kaydet
joblib.dump(best_model, 'model.pkl')
joblib.dump(list(X.columns), 'model_columns.pkl')
print("\nEn iyi model 'model.pkl' olarak kaydedildi!")

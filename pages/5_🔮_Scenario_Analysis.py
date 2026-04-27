import streamlit as st
import pandas as pd
from xgboost import XGBRegressor

st.title("🔮 سناریوسازی")

df = pd.read_csv(r"E:/data/soltani/soltani2.csv")

features = ["tmin","tmax","tem","RH","ws","o3","pm10","so2","no2"]
X = df[features]
y = df["CVD"]

model = XGBRegressor()
model.fit(X, y)

pollutant = st.selectbox("انتخاب آلاینده", ["pm10", "no2", "o3", "so2"])
change = st.slider("درصد تغییر آلاینده (%)", -50, 50, 10)

st.write("اثر تغییر آلاینده مدل‌سازی می‌شود...")

base_pred = model.predict(X).mean()

df_scenario = df.copy()
df_scenario[pollutant] *= (1 + change/100)

scenario_pred = model.predict(df_scenario[features]).mean()

diff = scenario_pred - base_pred

st.info(f"تغییر میانگین بروز CVD: {diff:.2f}")

import streamlit as st
import pandas as pd
from xgboost import XGBRegressor

st.title("🎯 پیش‌بینی آنلاین")

df = pd.read_csv(r"E:/data/soltani/soltani2.csv")

# مدل ساده پیش‌فرض XGB
features = ["tmin","tmax","tem","RH","ws","o3","pm10","so2","no2"]
X = df[features]
y = df["CVD"]

model = XGBRegressor()
model.fit(X, y)

st.subheader("ورودی‌ها")
vals = {}

for f in features:
    vals[f] = st.number_input(f, float(df[f].min()), float(df[f].max()), float(df[f].mean()))

if st.button("پیش‌بینی"):
    inp = pd.DataFrame([vals])
    pred = model.predict(inp)[0]
    st.success(f"پیش‌بینی CVD: {pred:.2f}")

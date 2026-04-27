import streamlit as st
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
from sklearn.ensemble import RandomForestRegressor
from xgboost import XGBRegressor
from lightgbm import LGBMRegressor
import numpy as np
import matplotlib.pyplot as plt

st.title("🤖 مدل‌های یادگیری ماشین")

df = pd.read_csv(r"E:/data/soltani/soltani2.csv")

target = st.selectbox("انتخاب متغیر هدف", ["CVD", "respiratory"])
features = ["tmin","tmax","tem","RH","ws","o3","pm10","so2","no2"]

X = df[features]
y = df[target]

test_size = st.slider("Test size", 0.1, 0.4, 0.2)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=test_size, random_state=42
)

model_name = st.radio("انتخاب مدل", ["RandomForest", "XGBoost", "LightGBM"])

if model_name == "RandomForest":
    n_estimators = st.slider("n_estimators", 50, 500, 200)
    model = RandomForestRegressor(n_estimators=n_estimators)

elif model_name == "XGBoost":
    lr = st.slider("learning_rate", 0.01, 0.3, 0.1)
    model = XGBRegressor(learning_rate=lr)

else:
    lr = st.slider("learning_rate", 0.01, 0.3, 0.1)
    model = LGBMRegressor(learning_rate=lr)

if st.button("آموزش مدل"):
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))

    st.success(f"RMSE: {rmse}")

    # Feature Importance
    st.subheader("اهمیت ویژگی‌ها")
    importances = model.feature_importances_
    fig, ax = plt.subplots()
    ax.barh(features, importances)
    st.pyplot(fig)

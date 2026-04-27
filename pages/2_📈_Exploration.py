import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.title("📈 تحلیل ویژگی‌ها و همبستگی‌ها")

df = pd.read_csv(r"E:/data/soltani/soltani2.csv")

numeric_cols = ["tmin","tmax","tem","RH","ws","o3","pm10","so2","no2",
                "CVD","maleC","femaleC","respiratory","maleR","femaleR"]

corr = df[numeric_cols].corr()

st.subheader("Heatmap همبستگی")
fig, ax = plt.subplots(figsize=(12,8))
sns.heatmap(corr, cmap="coolwarm", annot=False)
st.pyplot(fig)

# مقایسه بیماری‌ها
st.subheader("میانگین بیماری‌ها بر اساس ماه")
disease = st.selectbox("انتخاب بیماری", ["CVD", "respiratory"])

avg = df.groupby("month(shamsi)")[disease].mean()
st.bar_chart(avg)

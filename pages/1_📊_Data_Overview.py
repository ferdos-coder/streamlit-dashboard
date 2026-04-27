import streamlit as st
import pandas as pd
import altair as alt

st.title("📊 مرور داده‌ها")

df = pd.read_csv(r"E:/data/soltani/soltani2.csv")

st.subheader("نمایش داده‌ها")
st.dataframe(df.head())

# فیلتر تاریخ
years = st.multiselect("انتخاب سال", df["year(shamsi)"].unique())
if years:
    df = df[df["year(shamsi)"].isin(years)]

months = st.multiselect("انتخاب ماه", df["month(shamsi)"].unique())
if months:
    df = df[df["month(shamsi)"].isin(months)]

# نمودارهای دما
st.subheader("روند دما")
chart = alt.Chart(df).mark_line().encode(
    x="date1:T",
    y="tem:Q",
    tooltip=["date1", "tmin", "tmax", "tem"]
)
st.altair_chart(chart, use_container_width=True)

# آلودگی
st.subheader("روند آلودگی‌ها")
cols = st.multiselect("انتخاب آلاینده‌ها", ["o3", "pm10", "so2", "no2"])

if cols:
    st.line_chart(df.set_index("date1")[cols])

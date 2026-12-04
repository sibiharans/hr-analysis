import streamlit as st
from pathlib import Path

FIG = Path(__file__).parent / "reports" / "figures"

st.set_page_config(page_title="HR Attrition Analysis", layout="centered")
st.title("HR Attrition Analysis")
st.caption("IBM HR Analytics dataset: 1,470 employees")

st.header("1. Overtime and attrition")
st.image(str(FIG / "05_heatmap_attrition.png"),
         caption="Attrition rate (%) by department and overtime")
st.write("Employees who work overtime leave far more often: 30.5% vs 10.4%. "
         "Sales with overtime is highest at 34.8%.")

st.header("2. Pay by job role")
st.image(str(FIG / "01_bar_income_by_role.png"),
         caption="Average monthly income by job role")
st.write("Managers earn about 15,044 per month and Sales Representatives about 2,713, "
         "a gap of roughly 5.5 times.")
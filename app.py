import streamlit as st
from pathlib import Path
import pandas as pd, numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
st.set_page_config(page_title="Retail Outlier Investigation",layout="wide")
st.title("📊 Retail Outlier Investigation")
st.caption("Retail Outlier Investigation | Retail analytics")
st.info("Why use it? An outlier is a value far from the usual pattern. Investigate first; do not delete automatically because rare premium purchases can be real.")
up=st.file_uploader("Upload your CSV (optional)",type=["csv"])
@st.cache_data
def sample(): return pd.read_csv(Path(__file__).with_name("retail_customer_orders.csv"))
data=pd.read_csv(up) if up else sample()
if data.empty:
    st.error("The CSV contains no rows. Upload a non-empty dataset.")
    st.stop()
st.write("Business problem: Review unusually large orders and incomes before deciding whether they are errors.")
st.write("How it works: inspect data → apply the technique → review/export the result.")
st.dataframe(data.head(10),width="stretch")
numeric_cols=data.select_dtypes(include="number").columns.tolist()
if not numeric_cols:
    st.error("The CSV must contain at least one numeric column.")
    st.stop()
col=st.selectbox("Numeric column",numeric_cols)
fig,ax=plt.subplots(1,2,figsize=(11,4))
sns.histplot(data[col].dropna(),kde=True,ax=ax[0]); sns.boxplot(x=data[col],ax=ax[1])
st.pyplot(fig); plt.close(fig)
lo,hi=data[col].quantile(.01),data[col].quantile(.99)
flag=data[col].notna() & ((data[col]<lo)|(data[col]>hi))
st.metric("Rows to review",int(flag.sum()))
st.dataframe(data.loc[flag])
st.download_button("Download review rows",data.loc[flag].to_csv(index=False).encode(),"outlier_review.csv")

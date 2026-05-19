import streamlit as st
import pandas as pd
import os

st.title("Data Overview")

st.write("Current path:")
st.write(os.getcwd())

try:
    df = pd.read_csv("./data/bank.csv", sep=";")

    st.success("Dataset Loaded Successfully")
    st.write(df.head())

except Exception as e:
    st.error(e)
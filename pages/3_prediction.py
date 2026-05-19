import streamlit as st
import pandas as pd
from src.utils import load_model

model = load_model()

st.title("🔮 Prediction")

age = st.number_input(
    "Age",
    min_value=18,
    max_value=100
)

balance = st.number_input(
    "Balance"
)

housing = st.selectbox(
    "Housing Loan",
    [0,1]
)

loan = st.selectbox(
    "Personal Loan",
    [0,1]
)

if st.button("Predict"):

    data = pd.DataFrame({
        "age":[age],
        "balance":[balance],
        "housing":[housing],
        "loan":[loan]
    })

    prediction=model.predict(data)

    if prediction[0]==1:

        st.success(
            "Customer will Subscribe "
        )

    else:

        st.error(
            "Customer won't Subscribe "
        )
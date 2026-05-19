import streamlit as st
from src.preprocess import load_data
from src.model import train_model
from src.utils import save_model

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

st.title("🤖 Train Decision Tree")

df = load_data("data/bank.csv")

X = df.drop("y", axis=1)
y = df["y"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = train_model(
    X_train,
    y_train
)

pred = model.predict(X_test)

acc = accuracy_score(
    y_test,
    pred
)

save_model(model)

st.success(
    f"Model Accuracy: {acc:.2f}"
)
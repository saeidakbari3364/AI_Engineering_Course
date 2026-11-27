import streamlit as st
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

st.set_page_config(page_icon="🏠", page_title="House Price Prediction")
st.title("پیش بینی قیمت خانه")

data = {
    'area': [100, 120, 150, 160, 180, 190, 220],
    'room': [2, 3, 3, 4, 4, 5, 5],
    'age': [10, 5, 8, 3, 12, 2, 7],
    'floor': [1, 2, 3, 4, 5, 6, 7],
    'parking': [0, 0, 1, 1, 1, 1, 1],
    'price': [3000, 4200, 4800, 5400, 6000, 6700, 7500]

}

df = pd.DataFrame(data)

features = ["area", "room", "age", "floor", "parking"]


@st.cache_data
def train_model():
    model = LinearRegression()
    model.fit(df[features], df["price"])
    return model


model = train_model()
st.subheader("Features")
inputs = []


for name in features:
    inputs.append(st.number_input(name, value=0, step=1))


if st.button("Prediction"):
    X_input = np.array([inputs])
    pred = model.predict(X_input)[0]
    print(pred)
    st.success(f"Prediction Price is = {pred:.2f}")

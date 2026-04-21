import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8000"

st.title("🚀 ML Monitoring System")

option = st.sidebar.selectbox(
    "Select Operation",
    [
        "Upload Reference Data",
        "Upload Current Data",
        "Train Model",
        "Check Drift",
        "Predict"
    ]
)

if option == "Upload Reference Data":
    st.header("Upload Reference Dataset")

    file = st.file_uploader("Upload CSV", type=["csv"])

    if st.button("Upload Reference"):
        if file:
            response = requests.post(
                f"{BASE_URL}/upload-reference",
                files={"file": file}
            )
            st.success(response.json())
        else:
            st.warning("Please upload file")


elif option == "Upload Current Data":
    st.header("Upload Current Dataset")

    file = st.file_uploader("Upload CSV", type=["csv"])

    if st.button("Upload Current"):
        if file:
            response = requests.post(
                f"{BASE_URL}/upload-current",
                files={"file": file}
            )
            st.success(response.json())
        else:
            st.warning("Please upload file")


elif option == "Train Model":
    st.header("Train Model")

    target = st.text_input("Enter Target Column")

    if st.button("Train"):
        response = requests.post(
            f"{BASE_URL}/train",
            params={"target": target}
        )
        st.success(response.json())


elif option == "Check Drift":
    st.header("Drift Detection")

    if st.button("Check Drift"):
        response = requests.get(f"{BASE_URL}/check-drift")
        st.success(response.json())


elif option == "Predict":
    st.header("Make Prediction")

    file = st.file_uploader("Upload CSV", type=["csv"])

    if st.button("Predict"):
        if file:
            response = requests.post(
                f"{BASE_URL}/predict",
                files={"file": file}
            )
            st.success(response.json())
        else:
            st.warning("Upload file first")
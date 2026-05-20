import streamlit as st
import requests
import pandas as pd

st.title(
    "Fraud Link Analysis Dashboard"
)

st.header(
    "Upload Employees"
)

employee_file = st.file_uploader(
    "Employee Excel",
    type=["xlsx"],
    key="emp"
)

if employee_file:

    response = requests.post(

        "http://127.0.0.1:8000/upload/employees",

        files={

            "file":employee_file

        }

    )

    st.success(

        response.json()

    )

st.header(

    "Upload Customers"

)

customer_file = st.file_uploader(

    "Customer Excel",

    type=["xlsx"],

    key="cus"

)

if customer_file:

    response=requests.post(

        "http://127.0.0.1:8000/upload/customers",

        files={

            "file":customer_file

        }

    )

    st.success(

        response.json()

    )

if st.button(

    "RUN MATCH"

):

    results=requests.get(

        "http://127.0.0.1:8000/match"

    )

    data=results.json()

    df=pd.DataFrame(data)

    st.dataframe(df)
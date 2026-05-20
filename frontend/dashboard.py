import streamlit as st
import requests
import pandas as pd

API="https://disabled-haunt-stonewall.ngrok-free.dev"

st.set_page_config(
    layout="wide"
)

st.title(
    "🚨 Fraud Link Analysis Dashboard"
)

tab1,tab2,tab3=st.tabs(

    [
        "Upload",
        "Match",
        "OSINT"
    ]

)

###################
# MATCH TAB
###################

with tab2:

    st.header(
        "Run Fraud Matching"
    )

    if st.button(
        "RUN MATCH"
    ):

        try:

            r=requests.get(
                f"{API}/match/run"
            )

            data=r.json()

            st.write(
                "Backend response:"
            )

            st.json(data)

            df=pd.DataFrame(
                data
            )

            st.success(
                f"{len(df)} results found"
            )

            st.dataframe(
                df,
                use_container_width=True
            )

        except Exception as e:

            st.error(
                str(e)
            )

###################
# OSINT TAB
###################

with tab3:

    st.header(
        "Email Lookup"
    )

    email=st.text_input(
        "Email"
    )

    if st.button(
        "RUN EMAIL"
    ):

        r=requests.get(
            f"{API}/osint/email/{email}"
        )

        st.json(
            r.json()
        )

###################
# UPLOAD TAB
###################

with tab1:

    st.header(
        "Upload Employee Excel"
    )

    emp=st.file_uploader(
        "Employee File",
        type=["xlsx"]
    )

    if st.button(
        "UPLOAD EMPLOYEES"
    ):

        if emp:

            files={

                "file":(
                    emp.name,
                    emp,
                    "application/octet-stream"
                )

            }

            r=requests.post(

                f"{API}/upload/employees",

                files=files

            )

            st.json(
                r.json()
            )

    st.divider()

    st.header(
        "Upload Customer Excel"
    )

    cus=st.file_uploader(
        "Customer File",
        type=["xlsx"]
    )

    if st.button(
        "UPLOAD CUSTOMERS"
    ):

        if cus:

            files={

                "file":(
                    cus.name,
                    cus,
                    "application/octet-stream"
                )

            }

            r=requests.post(

                f"{API}/upload/customers",

                files=files

            )

            st.json(
                r.json()
            )
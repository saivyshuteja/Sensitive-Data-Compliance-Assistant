import streamlit as st


def render_sidebar():

    with st.sidebar:

        st.image(

            "https://img.icons8.com/color/96/security-checked.png",

            width=70

        )

        st.title("Security Assistant")

        st.markdown("---")

        st.success("Supported Files")

        st.write("📄 PDF")

        st.write("📃 TXT")

        st.write("📊 CSV")

        st.markdown("---")

        st.info(

"""
Workflow

Upload

↓

Detection

↓

Risk

↓

AI Summary

↓

Chat

↓

Download Report
"""

        )

        st.markdown("---")

        st.caption("Developed by Sai Teja")
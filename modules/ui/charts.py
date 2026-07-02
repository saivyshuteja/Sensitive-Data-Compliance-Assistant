import pandas as pd

import plotly.express as px

import streamlit as st


def detection_chart(results):

    categories = []

    counts = []

    for k, v in results.items():

        categories.append(

            k.replace("_", " ").title()

        )

        counts.append(

            len(v)

        )

    df = pd.DataFrame(

        {

            "Category": categories,

            "Count": counts

        }

    )

    fig = px.bar(

        df,

        x="Category",

        y="Count",

        color="Category",

        text="Count"

    )

    st.plotly_chart(

        fig,

        use_container_width=True
    )


def pie_chart(results):

    categories = []

    counts = []

    for k, v in results.items():

        if len(v) > 0:

            categories.append(

                k.replace("_", " ").title()

            )

            counts.append(

                len(v)

            )

    df = pd.DataFrame(

        {

            "Category": categories,

            "Count": counts

        }

    )

    fig = px.pie(

        df,

        names="Category",

        values="Count"

    )

    st.plotly_chart(

        fig,

        use_container_width=True
    )
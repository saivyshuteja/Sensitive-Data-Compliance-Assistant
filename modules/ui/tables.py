import pandas as pd

import streamlit as st


def detection_table(results):

    rows = []

    for category, values in results.items():

        for value in values:

            if isinstance(value, dict):

                masked = value.get("masked", value)

            else:

                masked = value

            rows.append(

                {

                    "Type": category.replace("_", " ").title(),

                    "Value": masked

                }

            )

    if rows:

        df = pd.DataFrame(rows)

        st.dataframe(

            df,

            use_container_width=True

        )

    else:

        st.info("No Sensitive Data Found.")
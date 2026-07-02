import streamlit as st

from modules.ui.charts import detection_chart

from modules.ui.charts import pie_chart

from modules.ui.tables import detection_table

from modules.ui.cards import metric_card


def dashboard(results, risk):

    st.header("📊 Dashboard")

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        metric_card(

            "Emails",

            len(results["emails"])

        )

    with c2:

        metric_card(

            "Phones",

            len(results["phones"])

        )

    with c3:

        metric_card(

            "PAN",

            len(results["pan_numbers"])

        )

    with c4:

        metric_card(

            "Aadhaar",

            len(results["aadhaar_numbers"])

        )

    c5, c6, c7 = st.columns(3)

    with c5:

        metric_card(

            "Passwords",

            len(results["passwords"])

        )

    with c6:

        metric_card(

            "API Keys",

            len(results["api_keys"])

        )

    with c7:

        metric_card(

            "Risk",

            risk["risk"]

        )

    st.divider()

    left, right = st.columns(2)

    with left:

        detection_chart(results)

    with right:

        pie_chart(results)

    st.divider()

    detection_table(results)
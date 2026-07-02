import streamlit as st

from modules.parser import DocumentParser
from modules.detector import SensitiveDataDetector
from modules.classifier import RiskClassifier
from modules.summarizer import ComplianceSummarizer
from modules.rag import RAGAssistant
from modules.ui.styles import load_css

from modules.ui.sidebar import render_sidebar

from modules.dashboard import dashboard


# --------------------------------------------------
# Streamlit Configuration
# --------------------------------------------------
st.set_page_config(
    page_title="Sensitive Data Compliance Assistant",
    page_icon="🔒",
    layout="wide"
)
load_css()

render_sidebar()

st.title("🔒 Sensitive Data Compliance Assistant")
st.write("Upload a PDF, TXT, or CSV document for AI-powered security analysis.")

# --------------------------------------------------
# File Upload
# --------------------------------------------------
uploaded_file = st.file_uploader(
    "Choose a document",
    type=["pdf", "txt", "csv"]
)

# --------------------------------------------------
# Process Uploaded File
# --------------------------------------------------
if uploaded_file:

    try:

        # ------------------------------------------
        # Parse Document
        # ------------------------------------------
        parser = DocumentParser()
        data = parser.parse_document(uploaded_file)

        st.success("✅ Document Parsed Successfully")

        # ------------------------------------------
        # Metadata
        # ------------------------------------------
        st.divider()
        st.header("📋 Document Metadata")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Filename", data["filename"])

        with col2:
            st.metric("File Type", data["file_type"])

        with col3:
            st.metric("File Size", f"{data['size_kb']} KB")

        col4, col5 = st.columns(2)

        with col4:
            st.metric("Characters", data["characters"])

        with col5:
            st.metric("Words", data["words"])

        # ------------------------------------------
        # Document Preview
        # ------------------------------------------
        st.divider()
        st.header("📄 Document Preview")

        st.text_area(
            "Extracted Text",
            data["text"],
            height=300
        )

        # ------------------------------------------
        # Sensitive Data Detection
        # ------------------------------------------
        detector = SensitiveDataDetector()
        results = detector.detect(data["text"])

        st.divider()
        st.header("🔍 Sensitive Data Detection")

        for category, values in results.items():

            with st.expander(
                category.replace("_", " ").title(),
                expanded=False
            ):

                if values:
                    st.success(f"{len(values)} Found")
                    st.write(values)

                else:
                    st.info("No matches found.")

        # ------------------------------------------
        # Risk Assessment
        # ------------------------------------------
        classifier = RiskClassifier()

        risk = classifier.classify(results)
        dashboard(

            results,
        
            risk
        
           )         

        st.divider()
        st.header("🚨 Risk Assessment")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Overall Risk",
                risk["risk"]
            )

        with col2:
            st.metric(
                "Risk Score",
                risk["score"]
            )

        st.subheader("Risk Breakdown")

        for category, value in risk["breakdown"].items():

            st.write(
                f"**{category.replace('_',' ').title()}** : "
                f"{value['count']} × "
                f"{value['weight']} = "
                f"{value['points']}"
            )

        # ------------------------------------------
        # AI Summary
        # ------------------------------------------
        st.divider()
        st.header("🤖 AI Compliance Summary")

        summarizer = ComplianceSummarizer()

        with st.spinner("Generating AI Summary..."):

            summary = summarizer.generate_summary(

                data["text"],
                results,
                risk["risk"]

            )

        st.markdown(summary)

        # ------------------------------------------
        # Chat with Document
        # ------------------------------------------
        st.divider()
        st.header("💬 Chat with Document")

        # Build vector database only once
        if "rag" not in st.session_state:

            rag = RAGAssistant()

            rag.build_vector_store(data["text"])

            st.session_state.rag = rag

        question = st.text_input(
            "Ask anything about the document"
        )

        if question:

            with st.spinner("Thinking..."):

                answer = st.session_state.rag.ask(question)

            st.success(answer["result"])

    except Exception as e:

        st.error(str(e))
# Sensitive-Data-Compliance-Assistant

# 🔒 Sensitive Data Compliance Assistant

An AI-powered document security and compliance assistant that detects sensitive information, classifies document risk, generates AI-based compliance reports, and enables users to chat with uploaded documents using Retrieval-Augmented Generation (RAG).

---

## 📌 Project Overview

Organizations frequently handle documents containing confidential information such as Aadhaar numbers, PAN numbers, bank details, passwords, API keys, employee information, and financial data. Manual inspection of these documents is time-consuming and error-prone.

The **Sensitive Data Compliance Assistant** automates this process by analyzing uploaded documents, identifying sensitive information, evaluating security risks, generating compliance recommendations, and providing an AI-powered document assistant for interactive question answering.

---

# ✨ Features

* 📄 Upload PDF, TXT, and CSV documents
* 🔍 Detect sensitive information using Regex + Validation
* 📊 Risk Classification (Low, Medium, High)
* 🤖 AI-generated Compliance & Security Summary
* 💬 Chat with uploaded document using RAG
* 📈 Interactive Dashboard with charts and metrics
* 🔒 Data Masking for sensitive information
* 📑 Professional Compliance Report Generation
* ☁️ Streamlit Web Application

---

# 🖥️ Demo

### Live Application

https://sensitive-data-compliance-assistant-qysjnen3w8qmabkynyxarp.streamlit.app/



# 🏗️ System Architecture

```text
                    User Upload
                         │
                         ▼
                  Document Parser
                         │
                         ▼
                Text Extraction Layer
                         │
      ┌──────────────────┼──────────────────┐
      ▼                  ▼                  ▼
 Sensitive Data     Risk Assessment       RAG
   Detection            Engine           Pipeline
      │                  │                  │
      └──────────────────┼──────────────────┘
                         ▼
             AI Compliance Summary
                         │
                         ▼
              Streamlit Dashboard
                         │
        ┌────────────────┴─────────────────┐
        ▼                                  ▼
 PDF Compliance Report             AI Chat Assistant
```

---

# ⚙️ Project Workflow

1. User uploads a document.
2. Document parser extracts text.
3. Sensitive information is detected using regex patterns and validation.
4. Risk score is calculated.
5. AI generates a compliance and security report.
6. Text is converted into embeddings.
7. Chroma vector database stores embeddings.
8. Users ask questions about the uploaded document.
9. AI retrieves relevant context and generates answers.

---

# 📁 Project Structure

```text
Sensitive-Data-Compliance-Assistant/

│── app.py
│── requirements.txt
│── README.md
│
├── modules/
│   ├── parser.py
│   ├── detector.py
│   ├── classifier.py
│   ├── summarizer.py
│   ├── rag.py
│   └── report_generator.py
│
├── utils/
│   ├── regex_patterns.py
│   ├── validators.py
│   ├── masking.py
│   └── helpers.py
│
├── prompts/
│   └── compliance_prompt.py
│
├── ui/
│   ├── dashboard.py
│   ├── sidebar.py
│   ├── charts.py
│   ├── cards.py
│   ├── tables.py
│   └── styles.py
│
├── reports/
│
├── assets/
│
└── vectorstore/
```

---

# 🧠 AI/ML Approach

## 1. Document Parsing

Supports:

* PDF
* TXT
* CSV

Libraries Used:

* PyMuPDF
* Pandas

---

## 2. Sensitive Data Detection

Regex patterns are used to detect:

* Aadhaar Numbers
* PAN Numbers
* Email Addresses
* Phone Numbers
* Credit Card Numbers
* Bank Account Numbers
* IFSC Codes
* API Keys
* Passwords
* Employee IDs
* Confidential Keywords

Additional validation is applied to reduce false positives.

---

## 3. Risk Classification

Each detected entity contributes weighted points.

Example:

| Data Type    | Weight |
| ------------ | ------ |
| Email        | 2      |
| Phone        | 2      |
| Employee ID  | 3      |
| IFSC         | 3      |
| Bank Account | 5      |
| PAN          | 8      |
| Aadhaar      | 10     |
| Password     | 12     |
| API Key      | 12     |

The final score determines:

* Low Risk
* Medium Risk
* High Risk

---

## 4. AI Compliance Summary

Uses:

* LangChain
* Groq LLM

The AI generates:

* Executive Summary
* Compliance Findings
* Security Risks
* Recommended Remediation
* Best Practices

---

## 5. Retrieval-Augmented Generation (RAG)

Workflow:

```text
Document

↓

Chunking

↓

Embeddings

↓

Chroma Vector Database

↓

Retriever

↓

Groq LLM

↓

Answer
```

This allows users to ask natural language questions about uploaded documents.

---

# 💻 Tech Stack

### Programming Language

* Python

### Frontend

* Streamlit

### AI / LLM

* LangChain
* Groq LLM

### Vector Database

* ChromaDB

### Embeddings

* Hugging Face Embeddings

### Data Processing

* Pandas

### PDF Processing

* PyMuPDF

### Visualization

* Plotly

### Report Generation

* ReportLab

### Utilities

* Python Regex
* python-dotenv

---


# 📊 Sample Workflow

Upload:

* Company_Report.pdf

Detected:

* Email
* Phone
* Aadhaar
* PAN
* Password
* API Key
* Employee ID
* Bank Details

Generated Output:

* Risk Score
* Compliance Report
* Security Recommendations
* AI Summary
* Interactive Chat

---

# 🔒 Security Considerations

* API keys are stored securely using environment variables.
* Sensitive information is masked before display.
* No uploaded documents are permanently stored.
* Vector embeddings are generated only for active analysis.

---

# ⚠️ Challenges Faced

* Parsing multiple document formats consistently.
* Handling overlapping regex matches (for example, Aadhaar vs. bank account numbers).
* Reducing false positives during sensitive data detection.
* Maintaining chat history in Streamlit.
* Designing prompts for accurate AI-generated compliance summaries.
* Integrating retrieval-based document question answering.

---

# 🚀 Future Improvements

* OCR support for scanned documents
* Multi-document analysis
* Automatic document redaction
* Role-based authentication
* Audit logging
* Support for GDPR, DPDP Act, HIPAA, PCI-DSS, and ISO 27001 compliance checks
* Cloud storage integration
* Advanced analytics dashboard
* Multi-language document support

---

# 📈 Future Scope

This project can be extended into a full enterprise Data Loss Prevention (DLP) platform by integrating cloud storage, identity management, policy enforcement, continuous monitoring, and automated compliance reporting.

---

# 👨‍💻 Author

**Sai Teja**

GitHub: https://github.com/saivyshuteja

LinkedIn: https://linkedin.com/in/adepusai

---

# 📄 License

This project was developed as part of an AI Innovation Internship assignment and is intended for educational and demonstration purposes.

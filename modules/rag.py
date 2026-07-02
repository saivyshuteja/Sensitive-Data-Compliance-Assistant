from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_huggingface import HuggingFaceEmbeddings

from langchain_community.vectorstores import Chroma

from langchain_core.documents import Document

from langchain_groq import ChatGroq

from langchain_classic.chains import RetrievalQA

from dotenv import load_dotenv

import os

load_dotenv()


class RAGAssistant:

    def __init__(self):

        self.embedding = HuggingFaceEmbeddings(

            model_name="sentence-transformers/all-MiniLM-L6-v2"

        )

        self.llm = ChatGroq(

            model="llama-3.3-70b-versatile",

            groq_api_key=os.getenv("GROQ_API_KEY")

        )

        self.vector_db = None

    def build_vector_store(

        self,

        text

    ):

        splitter = RecursiveCharacterTextSplitter(

            chunk_size=1000,

            chunk_overlap=200

        )

        docs = splitter.create_documents(

            [text]

        )

        self.vector_db = Chroma.from_documents(

            docs,

            self.embedding,

            persist_directory="vectorstore"

        )

    def ask(

        self,

        question

    ):

        retriever = self.vector_db.as_retriever()

        qa = RetrievalQA.from_chain_type(

            llm=self.llm,

            retriever=retriever

        )

        return qa.invoke(question)
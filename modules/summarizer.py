from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

from prompts.compliance_prompt import COMPLIANCE_PROMPT

load_dotenv()


class ComplianceSummarizer:

    def __init__(self):

        self.llm = ChatGroq(

            model="llama-3.3-70b-versatile",

            groq_api_key=os.getenv("GROQ_API_KEY"),

            temperature=0.2
        )

    def generate_summary(

        self,

        text,

        detections,

        risk

    ):

        prompt = ChatPromptTemplate.from_template(

            COMPLIANCE_PROMPT

        )

        chain = prompt | self.llm

        response = chain.invoke({

            "text": text[:6000],

            "detections": detections,

            "risk": risk

        })

        return response.content
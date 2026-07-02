"""
parser.py

Reads uploaded documents and extracts text.

Supported formats:
- PDF
- TXT
- CSV
"""

from pathlib import Path

import fitz
import pandas as pd


class DocumentParser:

    def __init__(self):
        pass

    def parse_document(self, uploaded_file):
        """
        Parse uploaded document.

        Returns
        -------
        dict
        """

        try:

            filename = uploaded_file.name
            extension = Path(filename).suffix.lower()

            if extension == ".pdf":
                text = self._read_pdf(uploaded_file)

            elif extension == ".txt":
                text = self._read_txt(uploaded_file)

            elif extension == ".csv":
                text = self._read_csv(uploaded_file)

            else:
                raise ValueError("Unsupported file format.")

            text = self.clean_text(text)

            return {
                "filename": filename,
                "file_type": extension,
                "size_kb": round(uploaded_file.size / 1024, 2),
                "text": text,
                "characters": len(text),
                "words": len(text.split())
            }

        except Exception as e:
            raise Exception(f"Unable to process document: {e}")

    def _read_pdf(self, uploaded_file):
        """
        Read PDF using PyMuPDF.
        """

        pdf = fitz.open(
            stream=uploaded_file.read(),
            filetype="pdf"
        )

        text = ""

        for page in pdf:
            text += page.get_text()

        pdf.close()

        return text

    def _read_txt(self, uploaded_file):
        """
        Read TXT file.
        """

        return uploaded_file.read().decode("utf-8")

    def _read_csv(self, uploaded_file):
        """
        Read CSV file.
        """

        df = pd.read_csv(uploaded_file)

        return df.to_string(index=False)

    def clean_text(self, text):
        """
        Clean extracted text.
        """

        text = text.replace("\n", " ")
        text = " ".join(text.split())

        return text
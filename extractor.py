import pdfplumber
import pandas as pd

def extract_order(file):
    if file.name.endswith(".pdf"):
        text = ""
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                text += page.extract_text()

        # VERY SIMPLE MVP EXTRACTION (mock AI)
        return [{
            "product_description": "Paracetamol 500mg",
            "quantity": 1000,
            "batch": ""
        }]

    elif file.name.endswith(".xlsx"):
        df = pd.read_excel(file)
        return df.to_dict(orient="records")

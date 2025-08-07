import json
import csv
import pdfplumber
from extractor.models import ExpenseReport
from extractor.ai.openai_fn import AIHelper


def json_to_csv(data: json, csv_path: str):
    entries = data.get("expenses", [])
    if not entries:
        print("No entries found in JSON.")
        return

    fieldnames = entries[0].keys()

    with open(csv_path, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(entries)

    print(f"CSV successfully written to: {csv_path}")


def extract_pdf_text(pdf_path, password=None) -> str:
    try:
        with pdfplumber.open(pdf_path, password=password) as secured_pdf:
            print("PDF decrypted and opened successfully.")
            text = "\n".join(
                page.extract_text() for page in secured_pdf.pages if page.extract_text()
            )
            return text
    except Exception as e:
        raise RuntimeError(f"Failed to extract text from PDF: {str(e)}")
    return None


def extract_ai_result(text: str) -> str:
    ai = AIHelper()
    result = ai.extract_result(text, ExpenseReport)
    return result

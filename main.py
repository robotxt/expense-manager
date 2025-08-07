import os
import argparse
from extractor.extract import extract_pdf_text, extract_ai_result, json_to_csv


def main(path, password="") -> str:
    text = extract_pdf_text(path, password=password)
    result = extract_ai_result(text)
    json_to_csv(result, "output.csv")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--path", type=str)
    parser.add_argument("--pwd", type=str)
    args = parser.parse_args()
    pdf_path = args.path

    if not os.path.exists(pdf_path):
        print("File not exists")

    result = main(pdf_path, password=args.pwd)
    print(result)

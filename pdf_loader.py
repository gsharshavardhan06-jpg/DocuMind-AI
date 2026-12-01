
import pymupdf


def extract_pdf_text(pdf_file):
    documents = []

    with pymupdf.open(
        stream=pdf_file.getvalue(),
        filetype="pdf"
    ) as pdf:

        for page_number, page in enumerate(pdf, start=1):
            text = page.get_text()

            if text.strip():
                documents.append({
                    "file_name": pdf_file.name,
                    "page": page_number,
                    "text": text
                })

    return documents

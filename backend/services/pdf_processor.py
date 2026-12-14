
import fitz


def extract_text_from_pdf(file_bytes):

    extracted_pages = []

    # Open PDF from uploaded file bytes
    with fitz.open(stream=file_bytes, filetype="pdf") as pdf:

        # Read each page
        for page_number, page in enumerate(pdf, start=1):

            text = page.get_text("text")

            extracted_pages.append({
                "page_number": page_number,
                "text": text
            })

    return extracted_pages

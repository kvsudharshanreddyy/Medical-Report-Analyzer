
import pdfplumber

def extract_text_from_pdf(file_bytes):
    """
    Extracts text from a PDF file using pdfplumber.
    """
    try:
        with pdfplumber.open(file_bytes) as pdf:
            text = ""
            for page in pdf.pages:
                text += page.extract_text() or ""
            return text.strip()
            
    except Exception as e:
        print(f"Error parsing PDF: {e}")
        return ""

import pdfplumber
import streamlit as st
from config.app_config import MAX_PDF_PAGES
from utils.validators import validate_pdf_file, validate_pdf_content

def extract_text_from_pdf(pdf_file):
    """Extract and validate text from PDF file."""
    try:
        # Validate file first
        is_valid, error = validate_pdf_file(pdf_file)
        if not is_valid:
            return error

        text = ""
        with pdfplumber.open(pdf_file) as pdf:
            if len(pdf.pages) > MAX_PDF_PAGES:
                return f"PDF exceeds maximum page limit of {MAX_PDF_PAGES}"
                
            for page in pdf.pages:
                page_text = page.extract_text() or ""
                # If page text is sparse/empty, check for tables (common in medical lab reports)
                if not page_text.strip():
                    tables = page.extract_tables() or []
                    for table in tables:
                        for row in table:
                            if row:
                                row_str = " | ".join(str(cell) for cell in row if cell is not None)
                                if row_str.strip():
                                    page_text += row_str + "\n"
                if page_text.strip():
                    text += page_text + "\n"
            
            if not text.strip():
                return "Could not extract text from PDF. Please ensure it's not a scanned document (it must contain selectable/searchable digital text)."
        
        # Validate extracted content
        is_valid, error = validate_pdf_content(text)
        if not is_valid:
            return error
            
        return text
    except Exception as e:
        return f"Error extracting text from PDF: {str(e)}"

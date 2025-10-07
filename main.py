import os
import re
import PyPDF2
from docx import Document

# Function: Extract text from uploaded PDF
def extract_text_from_pdf(pdf_file):
    reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

# Function: Clean text using regex
def clean_text(text):
    text = re.sub(r'\s+', ' ', text)  # Remove extra spaces
    text = re.sub(r'[^\w\s,.@-]', '', text)  # Remove unwanted characters
    return text.strip()

# Function: Generate Resume in DOCX
def generate_resume(data):
    doc = Document()

    # Add heading
    doc.add_heading(data.get("name", "Your Name"), 0)
    doc.add_paragraph(f"Email: {data.get('email', '')}")
    doc.add_paragraph(f"Phone: {data.get('phone', '')}")

    # Education
    doc.add_heading("Education", level=1)
    doc.add_paragraph(data.get("education", "Not provided"))

    # Experience
    doc.add_heading("Work Experience", level=1)
    doc.add_paragraph(data.get("experience", "Not provided"))

    # Skills
    doc.add_heading("Skills", level=1)
    doc.add_paragraph(data.get("skills", "Not provided"))

    # Role-based section
    doc.add_heading("Target Role", level=1)
    doc.add_paragraph(data.get("role", "Not specified"))

    # If extracted text exists (for uploaded resumes)
    if "extracted_text" in data:
        doc.add_heading("Extracted Resume Text", level=1)
        doc.add_paragraph(data["extracted_text"])

    # Save output
    output_dir = "output"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    file_path = os.path.join(output_dir, f"{data.get('name', 'resume')}_AutoCV.docx")
    doc.save(file_path)
    return file_path

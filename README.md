# Python-Batch-PDF-OCR
Batch convert scanned PDF documents into searchable PDFs using Python and Tesseract OCR.

# Python Batch PDF OCR

A Python-based batch PDF OCR tool that converts scanned PDF documents into searchable PDFs using Tesseract OCR and PyMuPDF.

## Features

- Batch processing of multiple PDF files.
- Extracts text from scanned PDF pages.
- Creates searchable PDF documents.
- Preserves the original PDF appearance.
- Adds an invisible OCR text layer.
- Supports multiple-page PDFs.
- Automatically creates the output directory.
- Skips files that have already been converted.
- Keeps original PDF files unchanged.

## Technologies Used

- Python
- PyMuPDF
- Tesseract OCR
- Pytesseract
- Pillow

## Requirements

- Python 3.9 or later
- Tesseract OCR
- Required Python libraries

## Installation

### 1. Install Python dependencies

```bash
pip install pymupdf pytesseract pillow
```

### 2. Install Tesseract OCR

Download and install Tesseract OCR:

https://github.com/UB-Mannheim/tesseract/wiki

### 3. Configure Tesseract

Update the Tesseract executable path in `pdf_ocr.py` according to your installation.

Example:

```python
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)
```

## Configuration

Update the input PDF paths in the `pdf_files` list:

```python
pdf_files = [
    r"C:\Documents\Input\document1.pdf",
    r"C:\Documents\Input\document2.pdf"
]
```

Set the destination folder:

```python
output_folder = r"C:\Documents\OCR_Output"
```

Add or remove PDF paths depending on the number of documents you want to process.

## How to Run

Open Command Prompt or PowerShell in the project directory.

Run:

```bash
python pdf_ocr.py
```

On Windows, you can also use:

```bash
py pdf_ocr.py
```

## Output

The converted PDFs are saved in the configured output directory.

Example:

```text
document1.pdf
document1_OCR.pdf
```

The output PDF contains an invisible OCR text layer, allowing users to search and select recognized text while retaining the original page appearance.

## Important Notes

- The original PDF files are not modified.
- OCR accuracy depends on image quality, resolution, language and document clarity.
- The default OCR language is English (`eng`).
- The script uses 300 DPI for page rendering.
- Existing output files are skipped rather than overwritten.
- Review OCR results for accuracy, especially for numbers and financial documents.

## License

This project is available under the MIT License.

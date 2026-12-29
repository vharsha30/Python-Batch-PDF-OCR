
import os
import pymupdf
import pytesseract
from PIL import Image

# Tesseract OCR installation path
# Change this if Tesseract is installed elsewhere.
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

# Input PDF files (replace with your own PDF paths)
pdf_files = [
    r"C:\Documents\Input\document1.pdf",
    r"C:\Documents\Input\document2.pdf",
    r"C:\Documents\Input\document3.pdf",
    r"C:\Documents\Input\document4.pdf",
    r"C:\Documents\Input\document5.pdf",
    r"C:\Documents\Input\document6.pdf",
    r"C:\Documents\Input\document7.pdf",
    r"C:\Documents\Input\document8.pdf",
    r"C:\Documents\Input\document9.pdf",
    r"C:\Documents\Input\document10.pdf"
]

# Output folder
output_folder = r"C:\Documents\OCR_Output"
os.makedirs(output_folder, exist_ok=True)

successful = 0
failed = 0
skipped = 0

for number, input_path in enumerate(pdf_files, start=1):
    pdf = None

    try:
        if not os.path.isfile(input_path):
            print("\nFILE NOT FOUND:", input_path)
            failed += 1
            continue

        filename = os.path.basename(input_path)
        name = os.path.splitext(filename)[0]

        output_path = os.path.join(
            output_folder, name + "_OCR.pdf"
        )

        if os.path.exists(output_path):
            print(f"\n[{number}/{len(pdf_files)}] SKIPPED: {filename}")
            skipped += 1
            continue

        print(f"\n[{number}/{len(pdf_files)}] Processing: {filename}")

        pdf = pymupdf.open(input_path)

        for page_number, page in enumerate(pdf, start=1):
            print(f"  Processing page {page_number}/{len(pdf)}...")

            pix = page.get_pixmap(dpi=300, alpha=False)

            image = Image.frombytes(
                "RGB",
                [pix.width, pix.height],
                pix.samples
            )

            data = pytesseract.image_to_data(
                image,
                lang="eng",
                output_type=pytesseract.Output.DICT
            )

            scale = 72 / 300

            for i, word in enumerate(data["text"]):
                word = word.strip()

                try:
                    confidence = float(data["conf"][i])
                except (ValueError, TypeError):
                    continue

                if not word or confidence < 30:
                    continue

                x = data["left"][i] * scale
                y = data["top"][i] * scale
                h = data["height"][i] * scale

                page.insert_text(
                    (x, y + h * 0.85),
                    word,
                    fontsize=max(4, min(24, h * 0.8)),
                    fontname="helv",
                    render_mode=3
                )

        pdf.save(output_path, garbage=4, deflate=True)
        successful += 1

        print("  SUCCESS:", output_path)

    except Exception as error:
        failed += 1
        print("  FAILED:", input_path)
        print("  ERROR:", error)

    finally:
        if pdf is not None:
            pdf.close()

print("\n========== OCR SUMMARY ==========")
print("Total files:", len(pdf_files))
print("Successful:", successful)
print("Failed:", failed)
print("Skipped:", skipped)
print("Output folder:", output_folder)
print("=================================")

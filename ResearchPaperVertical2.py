import os
import re
import json
import fitz  # PyMuPDF
import pytesseract
from PIL import Image
import io

# 🔹 Step 1: File Input
path = "C:\\Users\\ASUS\\Downloads\\Research Paper.pdf"
filename = path

# 🔹 Step 2: Validate File
if not os.path.exists(filename):
    print("File does not exist.")
    exit()

if not filename.lower().endswith(".pdf"):
    print("Only PDF files are allowed.")
    exit()

try:
    # 🔹 Step 3: Open PDF
    doc = fitz.open(filename)

    pdf_data = {}
    full_text = ""

    # 🔹 Step 4: Process Each Page
    for page_number in range(len(doc)):
        page = doc[page_number]
        page_text = ""
        image_detected = False

        # Extract machine-readable text
        text = page.get_text().strip()

        if text:
            page_text = text
        else:
            images = page.get_images(full=True)

            if images:
                image_detected = True

                for img in images:
                    xref = img[0]
                    base_image = doc.extract_image(xref)
                    image_bytes = base_image["image"]

                    image = Image.open(io.BytesIO(image_bytes))

                    ocr_text = pytesseract.image_to_string(image)

                    if ocr_text.strip():
                        page_text += ocr_text + "\n"

                if not page_text.strip():
                    page_text = "Image detected (No readable text found via OCR)."
            else:
                page_text = "Empty page."

        # Add page text to full document text
        full_text += page_text + "\n"

        # Store page-wise data
        pdf_data[f"Page_{page_number + 1}"] = {
            "Text_Content": page_text.strip(),
            "Image_Detected": image_detected
        }

    doc.close()

    # 🔹 Step 5: Extract Structured Data Using Regex

    # Title (First non-empty line)
    lines = [line.strip() for line in full_text.split("\n") if line.strip()]
    title = lines[0] if lines else None

    # Authors (Second non-empty line assumption)
    authors = lines[1] if len(lines) > 1 else None

    # Abstract
    abstract_match = re.search(
        r'Abstract(.*?)(Keywords|Introduction|1\.)',
        full_text,
        re.DOTALL | re.IGNORECASE
    )
    abstract = abstract_match.group(1).strip() if abstract_match else None

    # Keywords
    keywords_match = re.search(
        r'Keywords[:\-]?\s*(.*)',
        full_text,
        re.IGNORECASE
    )
    keywords = keywords_match.group(1).strip() if keywords_match else None

    # 🔹 Step 6: Combine Everything
    final_output = {
        "Structured_Data": {
            "Title": title,
            "Authors": authors,
            "Abstract": abstract,
            "Keywords": keywords
        },
        "Page_Wise_Content": pdf_data
    }

    # 🔹 Step 7: Convert to JSON
    with open("final_extracted_output.json", "w") as json_file:
        json.dump(final_output, json_file, indent=4)

    print("Extraction completed successfully!")
    print("Saved as final_extracted_output.json")

except Exception as e:
    print("Error processing PDF:", e)

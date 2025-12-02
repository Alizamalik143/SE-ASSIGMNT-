
# Import libraries
# PyMuPDF (fitz)   --> PDF pages ko image me convert karta hai
# EasyOCR          --> Pure python OCR (NO Tesseract required)
import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

import fitz
import easyocr

pdf_path = "FORM.pdf"

reader = easyocr.Reader(['en'], gpu=False)

doc = fitz.open(pdf_path)
text = ""

for i in range(len(doc)):
    page = doc.load_page(i)
    pix = page.get_pixmap(dpi=120)
    img = pix.tobytes("png")

    result = reader.readtext(img, detail=0)
    text += f"\n\n--- PAGE {i+1} ---\n" + "\n".join(result)

print(text)




import pymupdf
from pathlib import Path
import sys

def extract_pdf_metadata(pdf_path):

    document = pymupdf.open(pdf_path)

    metadata = document.metadata

    print("\n--- PDF METADATA ---")
    print("Title:", metadata.get("title"))
    print("Author:", metadata.get("author"))
    print("Subject:", metadata.get("subject"))
    print("Creator:", metadata.get("creator"))
    print("Total Pages:", document.page_count)

    document.close()
def extract_text_from_pdf(pdf_path):

    # Step 1: Check whether the PDF exists
    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    # Step 2: Check the file extension
    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Please provide a PDF file.")

    # Step 3: Open the PDF
    document = pymupdf.open(pdf_path)

    extracted_pages = []

    # Step 4: Read every page
    for page_number, page in enumerate(document, start=1):

        # Step 5: Extract text from the current page
        page_text = page.get_text("text")

        # Step 6: Add page number and extracted text
        extracted_pages.append(
            f"\n--- Page {page_number} ---\n{page_text}"
        )

    # Step 7: Close the PDF
    document.close()

    # Step 8: Combine all extracted pages
    extracted_text = "\n".join(extracted_pages)

    return extracted_text


def main():

    # Read the PDF path from the terminal
    if len(sys.argv) < 2:
        print("Usage: python src/extract_pdf.py <pdf_path>")
        return

    pdf_path = sys.argv[1]
    extract_pdf_metadata(pdf_path)

    try:
        # Extract PDF text
        text = extract_text_from_pdf(pdf_path)

        # Create output folder if it doesn't exist
        output_dir = Path("output")
        output_dir.mkdir(exist_ok=True)

        # Create output filename
        pdf_name = Path(pdf_path).stem
        output_file = output_dir / f"{pdf_name}.txt"

        # Save extracted text
        output_file.write_text(text, encoding="utf-8")

        print("PDF extraction successful!")
        print(f"Extracted characters: {len(text)}")
        print(f"Output saved at: {output_file}")

        if not text.strip():
            print("Warning: No text found. This may be a scanned PDF.")

    except (FileNotFoundError, ValueError) as error:
        print(f"Error: {error}")

    except Exception as error:
        print(f"PDF processing failed: {error}")


if __name__ == "__main__":
    main()



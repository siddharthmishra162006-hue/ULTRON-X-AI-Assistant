from pathlib import Path
from pypdf import PdfReader


def read_pdf(file_path):
    """Extract text from a PDF file."""
    path = Path(file_path).expanduser()

    if not path.is_file():
        return "I could not find that PDF file."

    if path.suffix.lower() != ".pdf":
        return "Please provide a PDF file."

    try:
        reader = PdfReader(str(path))
        pages_text = []

        for page in reader.pages:
            text = page.extract_text()
            if text:
                pages_text.append(text)

        extracted_text = "\n".join(pages_text).strip()

        if not extracted_text:
            return (
                "I could not extract text from this PDF. "
                "It may contain scanned images instead of selectable text."
            )

        return extracted_text

    except Exception as error:
        print("PDF Reader Error:", error)
        return "Sorry, I could not read this PDF."


def summarize_pdf(file_path):
    """Extract PDF text and summarize it using ULTRON's local AI."""
    from local_ai import ask_local_ai

    text = read_pdf(file_path)

    if text.startswith("I could not") or text.startswith("Please provide"):
        return text

    # Keep the prompt within a manageable size for the local model.
    text = text[:12000]

    prompt = (
        "Summarize the following PDF content in simple English. "
        "Use headings and bullet points. Preserve important facts "
        "and do not invent information.\n\n"
        f"PDF CONTENT:\n{text}"
    )

    try:
        return ask_local_ai(prompt)
    except Exception as error:
        print("PDF Summary Error:", error)
        return "Sorry, I could not summarize this PDF."

def ask_pdf_question(file_path, question):
    """Answer a question using the contents of a PDF."""
    from local_ai import ask_local_ai

    text = read_pdf(file_path)

    if text.startswith("I could not") or text.startswith("Please provide"):
        return text


    # Limit the document text for the local model.
    text = text[:12000]

    prompt = f"""
You are ULTRON X, a helpful document assistant.

Answer the questions using ONLY the information in the PDF below.
If the answer is not available in the document,say:
"The PDF does nor=t provide enough information to answer this questions."

Explain your answer in simple English.

PDF CONTENT:
{text}

QUESTIONS:
{question}
"""
    try:
        return ask_local_ai(prompt)
    except Exception as error:
        print("PDF Question Error:", error)
        return "Sorry, I could not answer that questions"

if __name__ == "__main__":
    pdf_path = input("Enter the full path of your PDF: ").strip().strip('"')

    print("\nReading PDF...")
    content = read_pdf(pdf_path)

    if content.startswith("I could not") or content.startswith("Please provide"):
        print(content)
    else:
        print("\nPDF text extracted successfully!")
        print("\nFirst 2000 characters:\n")
        print(content[:2000])

        choice = input("\nWould you like a summary? (yes/no): ").strip().lower()

        if choice in ("yes", "y"):
            print("\nULTRON is summarizing your PDF...\n")
            print(summarize_pdf(pdf_path))
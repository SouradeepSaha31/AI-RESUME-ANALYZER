from pdf_parser import extract_text_from_pdf, extract_text_from_docx
import re


def fix_character_spacing(text):
    """
    Fix character spacing caused by PDF extraction.
    """

    # Process each line separately
    lines = text.splitlines()

    cleaned_lines = []

    for line in lines:

        # Remove spaces between characters
        line = re.sub(r'(?<=\w) (?=\w)', '', line)

        # Replace multiple spaces with one space
        line = re.sub(r' {2,}', ' ', line)

        # Remove leading/trailing spaces
        line = line.strip()

        if line:
            cleaned_lines.append(line)

    return "\n".join(cleaned_lines)

raw_text = extract_text_from_pdf("./data/resumes/resume1.pdf")
print(fix_character_spacing(raw_text))
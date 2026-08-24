from pdf_parser import extract_text_from_pdf, extract_text_from_docx
from text_cleaner import final_cleaner

SECTION_ALIASES = {
    "summary": [
        "summary",
        "professional summary",
        "profile",
        "about me",
        "career objective",
        "objective"
    ],

    "skills": [
        "skills",
        "technical skills",
        "core skills",
        "key skills",
        "technical expertise"
    ],

    "experience": [
        "experience",
        "work experience",
        "professional experience",
        "employment history",
        "work history"
    ],

    "education": [
        "education",
        "academic background",
        "educational background",
        "academic qualifications"
    ],

    "projects": [
        "projects",
        "personal projects",
        "academic projects",
        "key projects"
    ],

    "certifications": [
        "certifications",
        "certificates",
        "professional certifications"
    ],

    "achievements": [
        "achievements",
        "awards",
        "honors"
    ],

    "languages": [
        "languages",
        "language skills"
    ]
}

def normalize_heading(line):
    return line.strip().lower()

def detect_section(line):
    normalize_line = normalize_heading(line)

    for section, alieses in SECTION_ALIASES.items():
        if normalize_line in alieses:
            return section
    return None

def extract_sections(text):
    sections = {}
    current_section = None
    lines = text.splitlines()

    for line in lines:
        line = line.strip()

        if not line:
            continue

        detected_section = detect_section(line)
        if detected_section:
            current_section = detected_section
            if current_section not in sections:
                sections[current_section] = []
        elif current_section:
            sections[current_section].append(line)

    return sections


raw_data = extract_text_from_pdf("./data/resumes/resume2.pdf")
plainedText, cleanedText, _ = final_cleaner(raw_data)
sec = extract_sections(cleanedText)

print("\n\n\n" + raw_data + "\n\n\n")
print("\n\n\n" + plainedText + "\n\n\n")
print("\n\n\n" + cleanedText + "\n\n\n")
print(len(sec))

for section, content in sec.items():

        print(f"\n--- {section.upper()} ---")

        for line in content:
            print(line)
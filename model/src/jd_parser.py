JD_SECTION_ALIASES = {
    "requirements": [
        "requirements",
        "job requirements",
        "requirements and qualifications"
    ],

    "qualifications": [
        "qualifications",
        "basic qualifications",
        "minimum qualifications"
    ],

    "responsibilities": [
        "responsibilities",
        "job responsibilities",
        "roles and responsibilities",
        "what you'll do",
        "what you will do"
    ],

    "skills": [
        "skills",
        "required skills",
        "technical skills",
        "technical requirements"
    ],

    "preferred": [
        "preferred qualifications",
        "preferred skills",
        "nice to have",
        "preferred requirements"
    ],

    "education": [
        "education",
        "educational requirements"
    ],

    "experience": [
        "experience",
        "work experience",
        "professional experience"
    ]
}

def normalize_heading(line):
    return line.strip().lower()

def detect_jd_section(line):

    normalized_line = normalize_heading(line)

    for section, aliases in JD_SECTION_ALIASES.items():

        if normalized_line in aliases:
            return section

    return None

def extract_jd_sections(text):

    sections = {}

    current_section = None

    lines = text.splitlines()

    for line in lines:

        line = line.strip()

        if not line:
            continue

        detected_section = detect_jd_section(line)

        if detected_section:
            current_section = detected_section

            if current_section not in sections:
                sections[current_section] = []

        elif current_section:
            sections[current_section].append(line)

    return sections

sample_jd = """
    Python Developer

    Responsibilities

    Develop backend applications.
    Build REST APIs.
    Maintain existing systems.

    Requirements

    Strong Python knowledge.
    Experience with Django.
    Knowledge of MongoDB.
    Familiarity with Git.

    Education

    Bachelor's degree in Computer Science.
    """

sections = extract_jd_sections(sample_jd)

for section, content in sections.items():

    print(f"\n--- {section.upper()} ---")

    for line in content:
        print(line)
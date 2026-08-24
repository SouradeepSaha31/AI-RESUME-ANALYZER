import re


# ============================================================
# 1. SKILL DATABASE
# ============================================================

SKILL_DATABASE = [
    # Programming Languages
    "python",
    "java",
    "c",
    "c++",
    "c#",
    "javascript",
    "typescript",
    "php",
    "ruby",
    "go",
    "rust",

    # Frontend
    "html",
    "css",
    "react",
    "angular",
    "vue",
    "next.js",
    "bootstrap",
    "tailwind css",

    # Backend
    "node.js",
    "express",
    "django",
    "flask",
    "spring boot",
    "laravel",

    # Databases
    "mongodb",
    "mysql",
    "postgresql",
    "sql",
    "sqlite",
    "redis",
    "oracle",

    # Tools / DevOps
    "git",
    "github",
    "gitlab",
    "docker",
    "kubernetes",
    "jenkins",

    # Cloud
    "aws",
    "azure",
    "google cloud",

    # Data Science / AI
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "data science",
    "numpy",
    "pandas",
    "scikit-learn",
    "tensorflow",
    "pytorch",

    # APIs / Other Technical Skills
    "rest api",
    "graphql",
    "json",
    "api",

    # General Skills
    "communication",
    "problem solving",
    "teamwork",
    "leadership",
    "time management"
]


# ============================================================
# 2. SKILL ALIASES
# ============================================================

# Key = standard skill name
# Values = different ways the skill may appear in a resume/JD

SKILL_ALIASES = {

    "javascript": [
        "javascript",
        "js"
    ],

    "typescript": [
        "typescript",
        "ts"
    ],

    "react": [
        "react",
        "react.js",
        "reactjs"
    ],

    "angular": [
        "angular",
        "angular.js",
        "angularjs"
    ],

    "vue": [
        "vue",
        "vue.js",
        "vuejs"
    ],

    "node.js": [
        "node.js",
        "nodejs",
        "node"
    ],

    "next.js": [
        "next.js",
        "nextjs",
        "next"
    ],

    "express": [
        "express",
        "express.js",
        "expressjs"
    ],

    "mongodb": [
        "mongodb",
        "mongo db",
        "mongo"
    ],

    "postgresql": [
        "postgresql",
        "postgres"
    ],

    "github": [
        "github",
        "git hub"
    ],

    "machine learning": [
        "machine learning",
        "ml"
    ],

    "deep learning": [
        "deep learning",
        "dl"
    ],

    "artificial intelligence": [
        "artificial intelligence",
        "ai"
    ],

    "data science": [
        "data science",
        "data scientist"
    ],

    "scikit-learn": [
        "scikit-learn",
        "sklearn"
    ],

    "rest api": [
        "rest api",
        "rest apis",
        "restful api",
        "restful apis"
    ],

    "tailwind css": [
        "tailwind css",
        "tailwind"
    ],

    "c++": [
        "c++"
    ],

    "c#": [
        "c#",
        "c sharp"
    ],

    "problem solving": [
        "problem solving",
        "problem-solving"
    ],

    "time management": [
        "time management",
        "time-management"
    ]
}


# ============================================================
# 3. CREATE A LOOKUP TABLE FOR ALIASES
# ============================================================

def build_alias_lookup():
    """
    Creates a dictionary where every alias points to
    its standard skill name.
    """

    alias_lookup = {}

    # Add normal skills
    for skill in SKILL_DATABASE:
        alias_lookup[skill.lower()] = skill.lower()

    # Add aliases
    for standard_skill, aliases in SKILL_ALIASES.items():

        for alias in aliases:
            alias_lookup[alias.lower()] = standard_skill.lower()

    return alias_lookup

# print(build_alias_lookup())
# ============================================================
# 4. EXTRACT SKILLS
# ============================================================

def extract_skills(text):
    """
    Finds known skills inside the given text.

    Returns a list of standardized skill names.
    """

    if not text:
        return []

    text = text.lower()

    alias_lookup = build_alias_lookup()

    found_skills = set()

    for alias, standard_skill in alias_lookup.items():

        # Escape special regex characters
        escaped_alias = re.escape(alias)

        # Word-boundary matching
        pattern = r"(?<!\w)" + escaped_alias + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.add(standard_skill)

    return sorted(found_skills)


# ============================================================
# 5. COMPARE RESUME SKILLS WITH JD SKILLS
# ============================================================

def compare_skills(resume_skills, jd_skills):
    """
    Compares skills found in the resume with skills
    required by the job description.
    """

    resume_set = set(resume_skills)
    jd_set = set(jd_skills)

    matched_skills = sorted(resume_set.intersection(jd_set))

    missing_skills = sorted(jd_set - resume_set)

    extra_skills = sorted(resume_set - jd_set)

    if len(jd_set) > 0:
        match_percentage = (
            len(matched_skills) / len(jd_set)
        ) * 100
    else:
        match_percentage = 0

    return {
        "matched": matched_skills,
        "missing": missing_skills,
        "extra": extra_skills,
        "match_percentage": round(match_percentage, 2)
    }


# ============================================================
# 6. TESTING
# ============================================================

if __name__ == "__main__":

    # --------------------------------------------------------
    # Sample Resume
    # --------------------------------------------------------

    resume_text = """
    John Doe

    Full Stack Developer with experience in JavaScript,
    ReactJS, Node.js, Express and MongoDB.

    Experienced in developing RESTful APIs and working
    with Git and GitHub.

    Also have knowledge of Python, Docker and Machine Learning.

    Strong communication and problem-solving skills.
    """


    # --------------------------------------------------------
    # Sample Job Description
    # --------------------------------------------------------

    jd_text = """
    We are looking for a Full Stack Developer.

    Requirements:

    Strong knowledge of JavaScript and React.js.
    Experience with Node.js and Express.js.
    Strong knowledge of MongoDB.
    Experience developing REST APIs.

    Knowledge of Docker and AWS is preferred.

    Good communication and problem-solving skills.
    """


    # --------------------------------------------------------
    # Extract Resume Skills
    # --------------------------------------------------------

    resume_skills = extract_skills(resume_text)

    print("\n==============================")
    print("RESUME SKILLS")
    print("==============================")

    for skill in resume_skills:
        print("-", skill)


    # --------------------------------------------------------
    # Extract JD Skills
    # --------------------------------------------------------

    jd_skills = extract_skills(jd_text)

    print("\n==============================")
    print("JOB DESCRIPTION SKILLS")
    print("==============================")

    for skill in jd_skills:
        print("-", skill)


    # --------------------------------------------------------
    # Compare Skills
    # --------------------------------------------------------

    result = compare_skills(
        resume_skills,
        jd_skills
    )

    print("\n==============================")
    print("SKILL COMPARISON")
    print("==============================")

    print("\nMatched Skills:")

    for skill in result["matched"]:
        print("-", skill)

    print("\nMissing Skills:")

    for skill in result["missing"]:
        print("-", skill)

    print("\nExtra Resume Skills:")

    for skill in result["extra"]:
        print("-", skill)

    print("\nSkill Match Percentage:")
    print(result["match_percentage"], "%")
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

def calculate_skill_similarity(resume_skills, jd_skills):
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


def calculate_tfidf_similarity(resume_text, jd_text):
    """
    Calculate similarity between resume and JD
    using TF-IDF and cosine similarity.
    """

    if not resume_text or not jd_text:
        return 0.0

    documents = [
        resume_text,
        jd_text
    ]

    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity_matrix = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )

    similarity_score = similarity_matrix[0][0]

    return round(similarity_score * 100, 2)


def calculate_embedding_similarity(resume_text, jd_text):
    """
    Calculate semantic similarity between resume and JD
    using sentence embeddings.
    """

    if not resume_text or not jd_text:
        return 0.0

    resume_embedding = embedding_model.encode(
        resume_text
    )

    jd_embedding = embedding_model.encode(
        jd_text
    )

    similarity = cosine_similarity(
        [resume_embedding],
        [jd_embedding]
    )[0][0]

    return round(similarity * 100, 2)


resume_text = """
    Developed predictive machine learning models
using Python and scikit-learn.
    """

jd_text = """
    Designed marketing posters and social media graphics
using Adobe Photoshop and Illustrator.
    """

resume_skills = [
        "python",
        "django",
        "mongodb",
        "rest api",
        "git",
        "docker"
    ]

jd_skills = [
        "python",
        "django",
        "mongodb",
        "rest api",
        "git",
        "docker",
        "aws"
    ]

    # Skill similarity
skill_result = calculate_skill_similarity(
        resume_skills,
        jd_skills
    )

    # TF-IDF similarity
tfidf_score = calculate_tfidf_similarity(
        resume_text,
        jd_text
    )

embedding_score = calculate_embedding_similarity(
     resume_text,
     jd_text
)

print("\n==============================")
print("SKILL SIMILARITY")
print("==============================")

print("Score:", skill_result["match_percentage"], "%")

print("\nMatched Skills:")
for skill in skill_result["matched"]:
        print("✓", skill)

print("\nMissing Skills:")
for skill in skill_result["missing"]:
        print("✗", skill)

print("\nExtra Skills:")
for skill in skill_result["extra"]:
        print("+", skill)

print("\n==============================")
print("TF-IDF SIMILARITY")
print("==============================")

print("Score:", tfidf_score, "%")

print("\n==============================")
print("SENTENCE EMBEDDING SIMILARITY")
print("==============================")

print("Score:", embedding_score, "%")
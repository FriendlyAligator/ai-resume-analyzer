from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_match(resume_text, job_description, matched_skills, jd_skills):

    # Cosine Similarity (Text Match)
    documents = [resume_text, job_description]
    tfidf = TfidfVectorizer()
    tfidf_matrix = tfidf.fit_transform(documents)
    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
    cosine_score = similarity[0][0] * 100

    # Skill Match Score
    if len(jd_skills) == 0:
        skill_score = 0
    else:
        skill_score = (len(matched_skills) / len(jd_skills)) * 100

    # Final Weighted Score
    final_score = (skill_score * 0.6) + (cosine_score * 0.4)

    return round(final_score, 2), round(skill_score, 2), round(cosine_score, 2)


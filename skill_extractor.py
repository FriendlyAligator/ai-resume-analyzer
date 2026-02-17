def extract_skills(text):

    skills_list = [
        "python", "java", "sql",
        "machine learning", "deep learning",
        "flask", "django", "react",
        "html", "css", "javascript",
        "docker", "aws"
    ]

    extracted = []

    for skill in skills_list:
        if skill in text:
            extracted.append(skill)

    return extracted

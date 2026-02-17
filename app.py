from flask import send_file
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import ListFlowable, ListItem
import os
from io import BytesIO
from flask import Flask, render_template, request
from resume_parser import extract_text_from_pdf
from skill_extractor import extract_skills
from matcher import calculate_match

app = Flask(__name__)
latest_result = {}


@app.route("/", methods=["GET", "POST"])
def index():

    global latest_result

    if request.method == "POST":

        resume_file = request.files["resume"]
        job_description = request.form["job_description"]

        resume_text = extract_text_from_pdf(resume_file)

        resume_skills = extract_skills(resume_text)
        jd_skills = extract_skills(job_description.lower())

        matched_skills = list(set(resume_skills) & set(jd_skills))
        missing_skills = list(set(jd_skills) - set(resume_skills))
        total_skills = len(matched_skills) + len(missing_skills)

        # Generate Smart Suggestions
        suggestions = []

        for skill in missing_skills:
            suggestions.append(
                f"Add a project demonstrating {skill} or mention hands-on experience with {skill} to strengthen your profile."
            )

        if not suggestions:
            suggestions.append(
                "Excellent alignment! Your resume strongly matches the job description."
            )


        match_score, skill_score, cosine_score = calculate_match(
            resume_text,
            job_description,
            matched_skills,
            jd_skills
        )

        # 🧠 Advanced Dynamic AI Summary

        matched_count = len(matched_skills)
        missing_count = len(missing_skills)

        if match_score >= 75:
            ai_summary = (
                f"You matched {matched_count} out of {total_skills} required skills. "
                "Your resume strongly aligns with this position. "
                "You appear to be a highly competitive candidate for this role."
            )

        elif match_score >= 50:
            ai_summary = (
                f"You matched {matched_count} out of {total_skills} required skills. "
                f"Strengthening your expertise in {', '.join(missing_skills)} "
                "would significantly improve your alignment with this role."
            )

        else:
            ai_summary = (
                f"You matched only {matched_count} out of {total_skills} required skills. "
                f"Consider developing experience in {', '.join(missing_skills)} "
                "and tailoring your resume more closely to the job description."
            )


        latest_result = {
        "score": match_score,
        "skill_score": skill_score,
        "cosine_score": cosine_score,
        "matched": matched_skills,
        "missing": missing_skills,
        "suggestions": suggestions,
        "summary": ai_summary
        }

        return render_template(
            "index.html",
            score=match_score,
            skill_score=skill_score,
            cosine_score=cosine_score,
            matched=matched_skills,
            missing=missing_skills,
            suggestions=suggestions,
            total_skills=total_skills,
            ai_summary=ai_summary
        )

    return render_template("index.html")

@app.route("/download-report")
def download_report():
    global latest_result

    if not latest_result:
        return "No report available. Please analyze a resume first."

    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer)
    elements = []

    styles = getSampleStyleSheet()

    title_style = styles["Heading1"]
    section_style = styles["Heading2"]
    normal = styles["Normal"]

    # Title
    elements.append(Paragraph("AI Resume Analysis Report", title_style))
    elements.append(Spacer(1, 20))

    # Scores Section
    elements.append(Paragraph("📊 Score Breakdown", section_style))
    elements.append(Spacer(1, 10))

    elements.append(Paragraph(f"Final Score: {latest_result['score']}%", normal))
    elements.append(Paragraph(f"Skill Match: {latest_result['skill_score']}%", normal))
    elements.append(Paragraph(f"Text Similarity: {latest_result['cosine_score']}%", normal))
    elements.append(Spacer(1, 20))

    # Matched Skills
    elements.append(Paragraph("✅ Matched Skills", section_style))
    elements.append(Spacer(1, 10))

    for skill in latest_result["matched"]:
        elements.append(Paragraph(f"• {skill}", normal))

    elements.append(Spacer(1, 20))

    # Missing Skills
    elements.append(Paragraph("❌ Missing Skills", section_style))
    elements.append(Spacer(1, 10))

    for skill in latest_result["missing"]:
        elements.append(Paragraph(f"• {skill}", normal))

    elements.append(Spacer(1, 20))

    # Suggestions
    elements.append(Paragraph("💡 Recommendations", section_style))
    elements.append(Spacer(1, 10))

    for suggestion in latest_result["suggestions"]:
        elements.append(Paragraph(f"• {suggestion}", normal))

    doc.build(elements)
    buffer.seek(0)

    elements.append(Spacer(1, 20))
    elements.append(Paragraph("■ AI Profile Summary", section_style))
    elements.append(Spacer(1, 10))

    elements.append(Paragraph(latest_result["summary"], normal))

    return send_file(
        buffer,
        as_attachment=True,
        download_name="AI_Resume_Report.pdf",
        mimetype="application/pdf"
    )


if __name__ == "__main__":
    app.run(debug=True)

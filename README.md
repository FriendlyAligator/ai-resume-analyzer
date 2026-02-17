🚀 AI Resume Analyzer

An intelligent web application that analyzes resumes against job descriptions and provides a match score, skill gap analysis, and improvement suggestions.

🌐 Live Demo:
👉 https://ai-resume-analyzer-7lb9.onrender.com


📌 Features

📄 Upload Resume (PDF)

🧠 Extract resume text automatically

🎯 Match resume with job description

📊 Skill Match Percentage

🔍 Missing Skills Detection

💡 Suggested Improvements

📈 Visual Progress Bar

🎨 Modern Glassmorphism UI

🌙 Dark Mode Support

📥 Downloadable PDF Report

☁️ Deployed on Render


🛠️ Tech Stack

i) Frontend

HTML

CSS (Glassmorphism UI)

JavaScript

ii) Backend

Python

Flask

Gunicorn (Production server)

Libraries Used

PyPDF2

ReportLab

Scikit-learn

NumPy

Jinja2

iii) Deployment

GitHub

Render


📂 Project Structure
AI-RESUME-ANALYZER/
│
├── app.py
├── matcher.py
├── resume_parser.py
├── skill_extractor.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css


⚙️ Installation (Run Locally)
1️⃣ Clone the repository
git clone https://github.com/FriendlyAligator/ai-resume-analyzer.git
cd ai-resume-analyzer

2️⃣ Create virtual environment
python -m venv venv

3️⃣ Activate environment

Windows:

venv\Scripts\activate

Mac/Linux:

source venv/bin/activate

4️⃣ Install dependencies
pip install -r requirements.txt

5️⃣ Run the application
python app.py


App will run on:

http://127.0.0.1:5000


🚀 Deployment

This project is deployed using:

Gunicorn

Python 3 runtime

requirements.txt for dependency installation

Start Command used:

gunicorn app:app


📊 How It Works

User uploads resume (PDF)

PDF text is extracted

Job description text is analyzed

Skills are extracted

Matching algorithm calculates:

Skill Match %

Text Similarity %

Final Score %

Missing skills are detected

Improvement suggestions generated

Optional PDF report is created


🔥 Future Improvements

User Authentication

Resume History Storage

Database Integration

AI-based Resume Suggestions

Custom Domain

Admin Dashboard


👨‍💻 Author

Sanskar Shaw

If you like this project, feel free to ⭐ star the repository.



Write LinkedIn post for this deployment

Just tell me 😎


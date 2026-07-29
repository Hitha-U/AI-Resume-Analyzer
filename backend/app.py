from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import re
import PyPDF2
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


app = Flask(__name__)
CORS(app)


UPLOAD_FOLDER = "uploads"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)



def extract_text_from_pdf(file_path):

    text = ""

    with open(file_path, "rb") as file:

        reader = PyPDF2.PdfReader(file)

        for page in reader.pages:

            content = page.extract_text()

            if content:
                text += content


    return text



def clean_text(text):

    text = text.lower()

    text = re.sub(
        r'[^a-z0-9+#.]',
        ' ',
        text
    )

    text = re.sub(
        r'\s+',
        ' ',
        text
    )

    return text



@app.route("/")
def home():

    return "AI Resume Analyzer Backend Running"



@app.route("/analyze", methods=["POST"])
def analyze():

    resume = request.files["resume"]

    job_description = request.form["job_description"]


    file_path = os.path.join(
        UPLOAD_FOLDER,
        resume.filename
    )


    resume.save(file_path)



    resume_text = extract_text_from_pdf(file_path)



    resume_clean = clean_text(resume_text)

    job_clean = clean_text(job_description)



    print("RESUME:", resume_clean)

    print("JOB:", job_clean)



    # Similarity calculation

    documents = [
        resume_clean,
        job_clean
    ]


    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform(documents)


    similarity = cosine_similarity(
        vectors[0:1],
        vectors[1:2]
    )


    match_percentage = round(
        similarity[0][0] * 100,
        2
    )



    # Skill detection

    skills = [
        "python",
        "java",
        "javascript",
        "react",
        "reactjs",
        "node",
        "nodejs",
        "mongodb",
        "mysql",
        "sql",
        "flask",
        "django",
        "machine learning",
        "artificial intelligence",
        "html",
        "css",
        "git",
        "github",
        "c++",
        "data structures",
        "algorithms"
    ]


    matched_skills = []

    missing_skills = []



    for skill in skills:

        if skill in job_clean:

            if skill in resume_clean:

                matched_skills.append(skill)

            else:

                missing_skills.append(skill)



    return jsonify({

        "match_percentage": match_percentage,

        "matched_skills": matched_skills,

        "missing_skills": missing_skills,

        "suggestion":
        "Add missing skills and highlight relevant projects to improve your resume score."

    })




if __name__ == "__main__":

    app.run(
        debug=True,
        port=5000
    )
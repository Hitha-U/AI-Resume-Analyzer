AI Resume Analyzer & Job Match System 🚀

An AI-powered web application that analyzes resumes using Natural Language Processing (NLP) techniques and compares them with job descriptions to calculate compatibility scores, identify missing skills, and provide improvement suggestions.

📌 Features

- 📄 Upload resume in PDF format
- 📝 Add job description
- 🤖 NLP-based resume and job matching
- 📊 Calculate resume-job match percentage
- ✅ Identify matched skills
- ❌ Detect missing skills
- 💡 Provide resume improvement suggestions

🛠️ Tech Stack

Frontend

- React.js
- Vite
- JavaScript
- HTML & CSS

Backend

- Python
- Flask
- Flask-CORS

Machine Learning / NLP

- TF-IDF Vectorization
- Cosine Similarity
- Scikit-learn

Other Tools

- PyPDF2 for PDF text extraction
- Git & GitHub

📂 Project Structure

AI-Resume-Analyzer
│
├── backend
│   ├── app.py
│   ├── uploads
│   └── venv
│
├── frontend
│   ├── src
│   ├── package.json
│   └── vite.config.js
│
└── README.md

⚙️ Installation & Setup

Backend Setup

Navigate to backend folder:

cd backend

Create virtual environment:

python -m venv venv

Activate environment:

Windows:

venv\Scripts\activate

Install dependencies:

pip install flask flask-cors PyPDF2 scikit-learn

Run backend:

python app.py

Backend will run on:

http://127.0.0.1:5000

---

Frontend Setup

Navigate to frontend folder:

cd frontend

Install packages:

npm install

Start React application:

npm run dev

Frontend will run on:

http://localhost:5173

🔍 How It Works

1. User uploads a resume PDF.
2. The system extracts text from the resume.
3. Job description is processed.
4. TF-IDF converts text into numerical vectors.
5. Cosine similarity calculates the compatibility score.
6. Skills are compared to identify missing technologies.
7. Suggestions are generated for resume improvement.

🎯 Future Enhancements

- AI-generated resume improvement suggestions
- Multiple resume comparison
- Database integration
- User authentication
- Advanced skill extraction using transformer models
- Resume ranking system

👩‍💻 Developed By

Hitha U

Computer Science Engineering Student

---

⭐ If you find this project useful, consider giving it a star!

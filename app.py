from flask import Flask, render_template, request
import PyPDF2

app = Flask(__name__)

skills_db = ["python", "java", "html", "css", "machine learning", "sql"]

def extract_text(file):
    pdf = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf.pages:
        text += page.extract_text()
    return text.lower()

def analyze_resume(text, job_desc):
    found_skills = [skill for skill in skills_db if skill in text]
    missing_skills = [skill for skill in skills_db if skill not in text]
    score = round((len(found_skills) / len(skills_db)) * 100, 2)
    return found_skills, missing_skills, score

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["resume"]
        job_desc = request.form["job"]

        text = extract_text(file)
        found, missing, score = analyze_resume(text, job_desc)

        return render_template("index.html",
                               found=found,
                               missing=missing,
                               score=score)

    return render_template("index.html")

app.run(debug=True)
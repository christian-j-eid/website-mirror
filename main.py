import time
from flask import Flask, render_template

app = Flask(__name__)
app.config["SEND_FILE_MAX_AGE_DEFAULT"] = 0

PROFILE = {
    "name": "Christian Eid",
    "tagline": "Developer · Designer · Builder",
    "about": (
        "I'm a computer scientist and developer with a B.A. from Skidmore College, graduating Magna Cum Laude. "
        "My work spans machine learning research, interactive 3D applications, data science, and full-stack web development. "
        "I've built neural networks from scratch, compared approximation algorithms for NP-Complete problems, "
        "and shipped real software for non-profits and schools. "
    ),
    "email": "ceid@skidmore.edu",
    "github": "https://github.com/christian-j-eid",
    "linkedin": "",
    "education": {
        "school": "Skidmore College",
        "location": "Saratoga Springs, NY",
        "degree": "B.A. in Computer Science",
        "honors": "Magna Cum Laude · 3.8 GPA",
        "minor": "Minor in Philosophy",
        "graduated": "2022",
    },
    "skills": [
        "Python", "Java", "JavaScript", "HTML/CSS",
        "NumPy", "SciPy", "Pandas", "TensorFlow", "Keras",
        "Flask", "SQL", "Linux", "Claude Code",
    ],
    "experience": [
        {
            "role": "Volunteer Website Developer & Data Analyst",
            "org": "CVI",
            "location": "Philadelphia, PA",
            "period": "Jul 2024 – Sep 2024",
            "bullets": [
                "Led transition to online event ticketing and donations; implemented digital payment infrastructure for a 501(c)(3) non-profit, handling event enrollment, sponsorships, and regulatory compliance.",
                "Administered and developed webpages using WordPress and HTML/CSS.",
                "Built Python and Pandas programs to ingest, clean, and restructure large client databases; documented solutions with clear developer notes for long-term maintainability.",
            ],
            "tags": ["Python", "Pandas", "HTML/CSS", "WordPress", "Data Engineering"],
        },
        {
            "role": "Computer Science Teacher",
            "org": "Penguin Coding School",
            "location": "Brooklyn, NY",
            "period": "Aug 2022 – Jul 2024",
            "bullets": [
                "Taught Python, JavaScript, HTML, CSS, and Lua to students aged 5–13 in classes of up to 8.",
                "Developed school-wide curriculums for Advanced Python and Roblox Studio Lua, adopted by all teachers.",
                "Independently built a webpage to host and showcase student web-development projects.",
                "Coached a First Lego League competitive team to the NY Semi-Finals; team won the FLL Innovation Award at the qualifying tournament.",
            ],
            "tags": ["Python", "JavaScript", "Lua", "HTML/CSS", "Curriculum Design"],
        },
        {
            "role": "Computer Science Peer Academic Coach",
            "org": "Skidmore College",
            "location": "Saratoga Springs, NY",
            "period": "Sep 2021 – May 2022",
            "bullets": [
                "Selected from all CS upperclassmen as one of six department PACs; one of two chosen to lead weekly review sessions.",
                "Provided one-on-one and group instruction in data structures, algorithms, debugging, and project management to all Skidmore CS undergraduates.",
                "Also taught problem solving, calculus, linear algebra, multivariate calculus, and differential equations.",
            ],
            "tags": ["Algorithms", "Data Structures", "Instruction", "Debugging"],
        },
        {
            "role": "Social Media Manager & Web Developer",
            "org": "Advanced Urological Care",
            "location": "New York, NY",
            "period": "Oct 2020 – Sep 2021",
            "bullets": [
                "Developed website content for a Manhattan-based healthcare practice.",
                "Launched and grew a TikTok presence to 14,000+ followers.",
            ],
            "tags": ["Web Content", "Digital Marketing"],
        },
    ],
    "projects": [
        {
            "title": "Kenwood 9400 3D Model Explorer",
            "description": (
                "An interactive 3D explorer for the Kenwood 9400 stereo receiver, built around "
                "a custom Blender model. Clickable components surface descriptions of each part's "
                "function and guide users through diagnosing common issues and tracing their source."
            ),
            "tags": ["Three.js", "JavaScript", "Blender"],
            "url": "",
            "source": "https://github.com/christian-j-eid/Kenwood9400Explorer",
        },
        {
            "title": "Neural Network Research & ML Benchmarking",
            "description": (
                "A from-scratch neural network implementation benchmarked against classical ML algorithms "
                "including Hard-SVM, Soft-SVM, and linear programming solvers. Evaluates time, efficiency, "
                "and accuracy across varying architectures, optimization algorithms, and loss functions on "
                "both linear and non-linear datasets."
            ),
            "tags": ["Python", "NumPy", "Neural Networks", "SVM", "Machine Learning"],
            "url": "",
            "source": "https://github.com/christian-j-eid/MachineLearningProject",
        },
        {
            "title": "NP-Complete Approximation Algorithm Research",
            "description": (
                "A comparative study of approximation algorithms across three NP-Complete problems, "
                "evaluating running time and solution optimality. Built with custom data structures, "
                "file I/O, and a structured testing suite."
            ),
            "tags": ["Python", "Algorithms", "Data Structures", "Complexity Theory"],
            "url": "",
            "source": "https://github.com/christian-j-eid/ComputabilityProject/tree/main",
        },
    ],
}


@app.route("/")
def index():
    return render_template("index.html", p=PROFILE, v=int(time.time()))


if __name__ == "__main__":
    app.run(debug=True)

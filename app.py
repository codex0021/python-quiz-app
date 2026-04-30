from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "mypass"

questions = [
    {
        "question": "What is the correct file extension for Python files?",
        "options": [".pt", ".py", ".pyt", ".python"],
        "answer": ".py"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["func", "define", "def", "function"],
        "answer": "def"
    },
    {
        "question": "What does HTML stand for?",
        "options": ["Hyper Text Markup Language", "High Text Machine Language", "Hyper Tabular Markup Language", "None of these"],
        "answer": "Hyper Text Markup Language"
    },
    {
        "question": "Which data type is used to store True or False in Python?",
        "options": ["int", "str", "bool", "float"],
        "answer": "bool"
    },
    {
        "question": "What symbol is used for comments in Python?",
        "options": ["//", "/*", "#", "--"],
        "answer": "#"
    }
]

@app.route("/")
def index():
    session.clear()
    return render_template("index.html")

@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    if "current" not in session:
        session["current"] = 0
        session["score"] = 0
        session["answers"] = []

    if request.method == "POST":
        selected = request.form.get("answer")

        if not selected:
            q = questions[session["current"]]
            return render_template("quiz.html", question=q, index=session["current"], total=len(questions), error="Please select an answer!")

        session["answers"].append(selected)

        if selected == questions[session["current"]]["answer"]:
            session["score"] += 1

        session["current"] += 1
        session.modified = True

    if session["current"] >= len(questions):
        return redirect(url_for("result"))

    q = questions[session["current"]]
    return render_template("quiz.html", question=q, index=session["current"], total=len(questions))

@app.route("/result")
def result():
    score = session.get("score", 0)
    total = len(questions)
    answers = session.get("answers", [])

    summary = []
    for i, q in enumerate(questions):
        user_ans = answers[i] if i < len(answers) else "No answer"
        summary.append({
            "question": q["question"],
            "your_answer": user_ans,
            "correct_answer": q["answer"],
            "is_correct": user_ans == q["answer"]
        })

    return render_template("result.html", score=score, total=total, summary=summary)

if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

questions = [
    {
        "question": "Quanto é 2 + 2?",
        "options": ["3", "4", "5"],
        "answer": "4"
    },
    {
        "question": "Qual é a capital do Brasil?",
        "options": ["Rio de Janeiro", "Brasília", "São Paulo"],
        "answer": "Brasília"
    },
    {
        "question": "Quanto é 5 x 3?",
        "options": ["15", "10", "20"],
        "answer": "15"
    }
]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    if request.method == "POST":
        score = 0
        for i in range(len(questions)):
            user_answer = request.form.get(f"question-{i}")
            if user_answer == questions[i]["answer"]:
                score += 1

        return redirect(url_for("result", score=score))

    return render_template("quiz.html", questions=questions)

@app.route("/result")
def result():
    score = request.args.get("score", 0)
    return render_template("result.html", score=score)

if __name__ == "__main__":
    app.run(debug=True)

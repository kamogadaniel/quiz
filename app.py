from flask import Flask, render_template, request
import json

app = Flask(__name__)

# Load questions from JSON
with open('questions.json', 'r') as f:
    questions = json.load(f)

@app.route('/')
def quiz():
    return render_template('quiz.html', questions=questions)

@app.route('/submit', methods=['POST'])
def submit():
    user_answers = request.form
    score = 0
    results = []

    for q in questions:
        qid = q['id']
        user_ans = user_answers.get(qid, "")
        correct = q['answer']
        is_correct = user_ans.strip().lower() == correct.strip().lower()
        if is_correct:
            score += 1
        results.append({
            'question': q['question'],
            'your_answer': user_ans,
            'correct_answer': correct,
            'is_correct': is_correct
        })

    return render_template('result.html', results=results, score=score, total=len(questions))

if __name__ == '__main__':
    app.run(debug=True)

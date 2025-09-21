from flask import Flask, request, jsonify


app = Flask(__name__)

questions = [
    {
        "id": 1,
        "question": "До Напівжосткокрилих не відносяться...",
        "options": ["Клопи", "Цикади", "Пилувальники", "Попелиці"],
        "answer": "Пилувальники"
    },
{
        "id": 2,
        "question": "Метелики з якого сімейства мають зовнішню та поведінкову подібність до колібрі?",
        "options": ["Бражники", "Совки", "П'ядуни", "Головчаки"],
        "answer": "Бражники"
    },
{
        "id": 3,
        "question": "Які комахи не відносяться до Тарганоподібних?",
        "options": ["Таракани", "Терміти", "Богомоли", "Одноденки"],
        "answer": "Одноденки"
    },
{
        "id": 4,
        "question": "Покемон комашиного типу, якого не було представленно у п'ятому поколінні",
        "options": ["Веніпід", "Севадл", "Сном", "Ларвеста"],
        "answer": "Сном"
    },
    {
        "id": 5,
        "question": "До якого класу відносяться іксодові кліщі?'?",
        "options": ["Комахи", "Павукоподібні", "Ракоподібні", "Багатоніжки"],
        "answer": "Павукоподібні"
    }
]

@app.route('/get_question/<int:q_id>', methods=['GET'])
def get_question(q_id):
    for q in questions:
        if q["id"] == q_id:
            return jsonify({
                "question": q["question"],
                "options": q["options"]
            })
    return jsonify({"error": "Питання не знайдено"}), 404

@app.route('/submit_answer', methods=['POST'])
def submit_answer():
    data = request.get_json()
    q_id = data.get("id")
    user_answer = data.get("answer")

    for q in questions:
        if q["id"] == q_id:
            correct = (q["answer"].lower() == user_answer.lower())
            return jsonify({
                "correct": correct,
                "correct_answer": q["answer"]
            })

    return jsonify({"error": "Питання не знайдено"}), 404

if __name__ == '__main__':
    app.run()
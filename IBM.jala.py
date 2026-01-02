from flask import Flask, jsonify

app = Flask(__name__)
@app.route("/")
def home():
    return "Student Database Backend Running Successfully"
student_list = [
    {
        "name": "Ravi",
        "department": "CSE",
        "year": 2,
        "email": "ravi@gmail.com"
    },
    {
        "name": "Anita",
        "department": "ECE",
        "year": 3,
        "email": "anita@gmail.com"
    }
]
@app.route("/get_students")
def get_students():
    return jsonify({
        "status": "success",
        "students": student_list
    })

if __name__ == "__main__":
    app.run(debug=True)
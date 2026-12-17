
from flask import Flask, request, jsonify
from Student import Student

app = Flask(__name__)
@app.route('/')
def home():
    return "Student API is running!"

# Store student information
students = {
    2005: Student(2005, "Laureen", 21, "CIS")
}


# GET: Display all students
@app.route('/students', methods=['GET'])
def get_students():
    result = [s.display_info() for s in students.values()]
    return jsonify(result)


# GET: Display one student
@app.route('/students/<int:student_id>', methods=['GET'])
def get_student(student_id):
    student = students.get(student_id)

    if student is None:
        return jsonify({"message": "Student not found"}), 404

    return jsonify(student.display_info())


# POST: Add a student
@app.route('/students', methods=['POST'])
def add_student():
    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({"message": "Invalid JSON"}), 400

    try:
        student_id = int(data["studentID"])
        name = data["name"]
        age = int(data["age"])
        course = data["course"]
    except (KeyError, TypeError, ValueError):
        return jsonify({"message": "Invalid student information"}), 400

    if student_id <= 0 or age < 0:
        return jsonify({"message": "Invalid ID or age"}), 400

    if not isinstance(name, str) or not name.strip():
        return jsonify({"message": "Invalid name"}), 400

    if not isinstance(course, str) or not course.strip():
        return jsonify({"message": "Invalid course"}), 400

    if student_id in students:
        return jsonify({"message": "Student already exists"}), 409

    new_student = Student(student_id, name, age, course)
    students[student_id] = new_student

    return jsonify({
        "message": "Student added successfully",
        "student": new_student.display_info()
    }), 201


# PUT: Update a student
@app.route('/students/<int:student_id>', methods=['PUT'])
def update_student(student_id):
    if student_id not in students:
        return jsonify({"message": "Student not found"}), 404

    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({"message": "Invalid JSON"}), 400

    try:
        name = data["name"]
        age = int(data["age"])
        course = data["course"]
    except (KeyError, TypeError, ValueError):
        return jsonify({"message": "Invalid student information"}), 400

    if age < 0:
        return jsonify({"message": "Invalid age"}), 400

    if not isinstance(name, str) or not name.strip():
        return jsonify({"message": "Invalid name"}), 400

    if not isinstance(course, str) or not course.strip():
        return jsonify({"message": "Invalid course"}), 400

    updated_student = Student(student_id, name, age, course)
    students[student_id] = updated_student

    return jsonify({
        "message": "Student updated successfully",
        "student": updated_student.display_info()
    })


# DELETE: Delete a student
@app.route('/students/<int:student_id>', methods=['DELETE'])
def delete_student(student_id):
    if student_id not in students:
        return jsonify({"message": "Student not found"}), 404

    del students[student_id]

    return jsonify({"message": "Student deleted successfully"})


if __name__ == '__main__':
    app.run(debug=True)

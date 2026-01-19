from database import students_collection

def add_student_service(student_id, name, email):
    student = {
        "_id": student_id,
        "name": name,
        "email": email,
        "course_enrolled": []
    }
    students_collection.insert_one(student)

def get_all_students_service():
    return list(students_collection.find())
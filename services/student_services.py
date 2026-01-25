from database import students_collection


def add_student_service(student_id, name, email):
    student = {
        "_id": student_id,
        "name": name,
        "email": email
    }
    students_collection.insert_one(student)


def get_student_service(student_id):
    return students_collection.find_one({"_id": student_id})


def get_all_students_service():
    return list(students_collection.find({}, {"_id": 1, "name": 1, "email": 1}))


def delete_student_service(student_id):
    students_collection.delete_one({"_id": student_id})

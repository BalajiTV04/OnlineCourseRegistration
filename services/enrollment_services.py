from database import students_collection, enrollment_collection, courses_collection
from datetime import datetime


# ---------------- ENROLL COURSE ----------------
def enroll_course_service(student_id, course_id):
    # Check student exists
    student = students_collection.find_one({"_id": student_id})

    if not student:
        return False

    # Update student collection
    students_collection.update_one(
        {"_id": student_id},
        {"$addToSet": {"course_enrolled": course_id}}
    )

    # Insert enrollment record
    enrollment_collection.insert_one({
        "student_id": student_id,
        "course_id": course_id,
        "enroll_date": datetime.now().strftime("%d-%m-%Y")
    })

    return True


# ---------------- STUDENT → MY COURSES ----------------
def get_enrolled_courses_service(student_id):
    enrollments = enrollment_collection.find({"student_id": student_id})

    course_ids = [e["course_id"] for e in enrollments]

    if not course_ids:
        return []

    return list(
        courses_collection.find({"_id": {"$in": course_ids}})
    )


# ---------------- ADMIN → VIEW ALL ENROLLMENTS ----------------
def get_all_enrollments_service():
    return list(enrollment_collection.find())


 


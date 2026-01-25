from database import students_collection, enrollment_collection, courses_collection
from datetime import datetime


def enroll_course_service(student_id, course_id):
    # Check if student exists
    if not students_collection.find_one({"_id": student_id}):
        return False

    # Optional: check if already enrolled (prevents duplicates)
    if enrollment_collection.find_one({"student_id": student_id, "course_id": course_id}):
        return False

    enrollment_collection.insert_one({
        "student_id": student_id,
        "course_id": course_id,
        "enroll_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })
    return True


def get_enrolled_courses_service(student_id):
    enrollments = enrollment_collection.find({"student_id": student_id})
    course_ids = [e["course_id"] for e in enrollments]

    if not course_ids:
        return []

    return list(courses_collection.find({"_id": {"$in": course_ids}}))


def get_all_enrollments_service():
    return list(enrollment_collection.find())


def delete_enrollment_service(student_id, course_id):
    enrollment_collection.delete_one({"student_id": student_id, "course_id": course_id})

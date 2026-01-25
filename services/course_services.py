from database import courses_collection


def add_course_service(course_id, course_name, duration, fees):
    course = {
        "_id": course_id,
        "course_name": course_name,
        "duration": duration,
        "fees": fees
    }
    courses_collection.insert_one(course)


def get_all_courses_service():
    return list(courses_collection.find())


def delete_course_service(course_id):
    courses_collection.delete_one({"_id": course_id})

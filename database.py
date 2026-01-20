from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["course_db"]

students_collection   = db["students"]
courses_collection    = db["courses"]
enrollment_collection = db["enrollments"]
from flask import Flask, render_template, request, redirect, url_for, session
from database import courses_collection

from services.student_services import (
    add_student_service,
    get_student_service,
    get_all_students_service,
    delete_student_service
)

from services.course_services import (
    add_course_service,
    get_all_courses_service,
    delete_course_service
)

from services.enrollment_services import (
    enroll_course_service,
    get_enrolled_courses_service,
    get_all_enrollments_service,
    delete_enrollment_service
)

app = Flask(__name__)
app.secret_key = "secret123"


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/student/register", methods=["GET", "POST"])
def student_register():
    if request.method == "POST":
        student_id = request.form["student_id"]
        name = request.form["name"]
        email = request.form["email"]

        if get_student_service(student_id):
            return render_template("student_register.html", error="Student ID already exists")

        add_student_service(student_id, name, email)
        session["student_id"] = student_id
        return redirect(url_for("courses"))

    return render_template("student_register.html")

@app.route("/courses")
def courses():
    courses_list = get_all_courses_service()
    return render_template("courses.html", courses=courses_list)


@app.route("/enroll", methods=["POST"])
def enroll():
    student_id = request.form.get("student_id")
    course_id = request.form.get("course_id")

    if not student_id or not course_id:
        return render_template(
            "courses.html",
            courses=get_all_courses_service(),
            error="Missing student ID or course ID"
        )

    success = enroll_course_service(student_id, course_id)

    if not success:
        return render_template(
            "courses.html",
            courses=get_all_courses_service(),
            error="❌ Invalid Student ID or enrollment failed"
        )

    session["student_id"] = student_id
    return redirect(url_for("my_courses"))

@app.route("/my-courses", methods=["GET", "POST"])
def my_courses():
    courses = []
    error = None
    student_id = None
    student_name = None

    if request.method == "POST":
        student_id = request.form.get("student_id")
    else:
        student_id = session.get("student_id")

    if student_id:
        student = get_student_service(student_id)
        if student:
            student_name = student.get("name", "Unknown")
            courses = get_enrolled_courses_service(student_id)
            if not courses:
                error = "No courses enrolled yet."
        else:
            error = "❌ Student not found"

    return render_template(
        "my_courses.html",
        courses=courses,
        error=error,
        student_id=student_id,
        student_name=student_name
    )

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        if username == "admin" and password == "admin123":
            session["admin"] = True
            return redirect(url_for("admin_dashboard"))
        else:
            return render_template("admin_login.html", error="Invalid credentials")

    return render_template("admin_login.html")

@app.route("/admin/dashboard")
def admin_dashboard():
    if not session.get("admin"):
        return redirect(url_for("admin_login"))

    return render_template(
        "admin_dashboard.html",
        students=get_all_students_service(),
        courses=get_all_courses_service(),
        enrollments=get_all_enrollments_service()
    )

@app.route("/admin/add-course", methods=["GET", "POST"])
def admin_add_course():
    if not session.get("admin"):
        return redirect(url_for("admin_login"))

    if request.method == "POST":
        course_id = request.form.get("course_id")

        if courses_collection.find_one({"_id": course_id}):
            return render_template("admin_add_course.html", error="Course ID already exists")

        add_course_service(
            course_id,
            request.form.get("course_name"),
            request.form.get("duration"),
            request.form.get("fees")
        )
        return redirect(url_for("admin_dashboard"))

    return render_template("admin_add_course.html")

@app.route("/admin/delete-student/<student_id>", methods=["POST"])
def admin_delete_student(student_id):
    if not session.get("admin"):
        return redirect(url_for("admin_login"))

    delete_student_service(student_id)
    return redirect(url_for("admin_dashboard"))

@app.route("/admin/delete-course/<course_id>", methods=["POST"])
def admin_delete_course(course_id):
    if not session.get("admin"):
        return redirect(url_for("admin_login"))

    delete_course_service(course_id)
    return redirect(url_for("admin_dashboard"))

@app.route("/admin/delete-enrollment", methods=["POST"])
def admin_delete_enrollment():
    if not session.get("admin"):
        return redirect(url_for("admin_login"))

    student_id = request.form.get("student_id")
    course_id = request.form.get("course_id")
    delete_enrollment_service(student_id, course_id)
    return redirect(url_for("admin_dashboard"))

@app.route("/admin/logout")
def admin_logout():
    session.clear()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
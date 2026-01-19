from flask import Flask, render_template, request, redirect, url_for, session
from services.student_services import add_student_service, get_all_students_service
from services.course_services import add_course_service, get_all_courses_service
from services.enrollment_services import (
    enroll_course_service,
    get_enrolled_courses_service,
    get_all_enrollments_service
)

app = Flask(__name__)
app.secret_key = "admin_secret_key"  

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    error = None
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == "admin" and password == "admin123":
            session["admin"] = True
            return redirect(url_for("admin_dashboard"))
        else:
            error = "Invalid Admin Credentials"

    return render_template("admin_login.html", error=error)


@app.route("/admin/logout")
def admin_logout():
    session.pop("admin", None)
    return redirect(url_for("index"))


@app.route("/admin/dashboard")
def admin_dashboard():
    if not session.get("admin"):
        return redirect(url_for("admin_login"))

    students = get_all_students_service()
    courses = get_all_courses_service()
    enrollments = get_all_enrollments_service()

    return render_template(
        "admin_dashboard.html",
        students=students,
        courses=courses,
        enrollments=enrollments
    )

@app.route("/admin/add-course", methods=["GET", "POST"])
def add_course():
    if not session.get("admin"):
        return redirect(url_for("admin_login"))

    if request.method == "POST":
        add_course_service(
            request.form["course_id"],
            request.form["course_name"],
            request.form["duration"],
            request.form["fees"]
        )
        return redirect(url_for("add_course"))

    return render_template("admin_add_course.html")


@app.route("/student/register", methods=["GET", "POST"])
def student_register():
    if request.method == "POST":
        add_student_service(
            request.form["student_id"],
            request.form["name"],
            request.form["email"]
        )
        return redirect(url_for("view_courses"))

    return render_template("student_register.html")


@app.route("/courses")
def view_courses():
    courses = get_all_courses_service()
    return render_template("courses.html", courses=courses)


@app.route("/enroll", methods=["POST"])
def enroll():
    student_id = request.form["student_id"]
    course_id = request.form["course_id"]

    result = enroll_course_service(student_id, course_id)

    if not result:
        courses = get_all_courses_service()
        return render_template(
            "courses.html",
            courses=courses,
            error="❌ Invalid Student ID"
        )

    return render_template("success.html")

@app.route("/my-courses", methods=["GET", "POST"])
def my_courses():
    courses = []
    error = None

    if request.method == "POST":
        student_id = request.form["student_id"]
        courses = get_enrolled_courses_service(student_id)

        if not courses:
            error = "⚠️ No courses enrolled for this Student ID"

    return render_template(
        "my_courses.html",
        courses=courses,
        error=error
    )

if __name__ == "__main__":
    app.run(debug=True)

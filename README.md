# CourseSphere - Online Course Registration

A web application built with Flask for managing online course registrations. Students can register, view available courses, and enroll in them. Administrators can manage courses and view enrollment statistics.

## Features

### For Students:
- Register with student ID, name, and email
- Browse available courses
- Enroll in courses
- View enrolled courses

### For Admins:
- Secure login to admin dashboard
- Add new courses (ID, name, duration, fees)
- View all students, courses, and enrollments
- Delete students, courses, and enrollments

## Tech Stack

- **Backend**: Python Flask
- **Database**: MongoDB
- **Frontend**: HTML5, CSS3
- **Session Management**: Flask Sessions

## Installation

1. **Clone the repository:**
   ```
   git clone https://github.com/BalajiTV04/OnlineCourseRegistration.git
   cd OnlineCourseRegistration
   ```

2. **Install dependencies:**
   ```
   pip install flask pymongo
   ```

3. **Start MongoDB:**
   Ensure MongoDB is running on `localhost:27017`. You can start it with:
   ```
   mongod
   ```
   Or if using MongoDB Atlas, update the connection string in `database.py`.

4. **Run the application:**
   ```
   python app.py
   ```

   The app will run on `http://localhost:5000`

## Usage

### Student Workflow:
1. Register as a student from the homepage.
2. Browse courses and enroll.
3. View your enrolled courses.

### Admin Workflow:
- Login with username: `admin`, password: `admin123`
- Access dashboard to add courses, view data, and delete records.

## Project Structure

- `app.py`: Main Flask application
- `database.py`: MongoDB connection and collections
- `services/`: Business logic for students, courses, and enrollments
- `templates/`: HTML templates for the web interface

## Contributing

Contributions are welcome! Please fork the repository and submit a pull request.

## License

This project is open source and available under the [MIT License](LICENSE).

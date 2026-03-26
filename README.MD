# Course Management System (CMS)

A comprehensive course management system built with Flask and SQLite, featuring modern professional UI, user authentication, role-based access control, and complete course administration capabilities.

## 🚀 Features

### 🎨 **Professional UI/UX**
- Modern white theme design inspired by Coursera and Great Learning
- Responsive design that works on all devices
- Professional navigation with mobile menu support
- Clean, intuitive interface with FontAwesome icons

### 👥 **User Roles & Permissions**
- **Students**: Browse courses, enroll, track progress, view assignments
- **Instructors**: Create courses, manage content, track student progress
- **Administrators**: Full system control, user management, system statistics

### 📊 **Real-Time Dashboard**
- Role-based dashboards with live database statistics
- Student: Enrolled courses, assignments, progress tracking
- Instructor: Created courses, student enrollment, assignment management
- Admin: System overview, user statistics, course analytics

### 🎓 **Course Management**
- Professional course creation with comprehensive forms
- Course catalog with search, filter, and sort capabilities
- Detailed course pages with enrollment functionality
- Assignment management and tracking

### 👤 **User Management**
- Complete user administration panel
- Real-time user statistics and role distribution
- Search, filter, and bulk user operations
- Secure authentication and authorization

### 🔐 **Security Features**
- Flask-Login for secure session management
- Role-based access control
- Password hashing and validation
- Protected routes and permissions

## 📁 Project Structure

```
cms/
├── app.py                    # Main Flask application with all routes
├── templates/                 # HTML templates with professional design
│   ├── base.html             # Base template with navigation
│   ├── index.html            # Landing page
│   ├── login.html           # Login form
│   ├── signup.html          # Registration form
│   ├── dashboard.html       # User dashboard (role-based)
│   ├── admin_dashboard.html # Admin-specific dashboard
│   ├── courses.html         # Course catalog with search/filter
│   ├── course_details.html  # Individual course view
│   ├── create_course.html   # Professional course creation form
│   └── user_management.html # User management panel
├── static/                   # Static assets
│   ├── (CSS files)         # Professional styling
│   └── (media files)       # Images and videos
├── venv/                    # Virtual environment
├── cms.db                  # SQLite database
├── requirements.txt        # Python dependencies
├── requirements_simple.txt # Simplified dependencies
├── config.py              # Configuration settings
└── README.md              # This documentation
```

## 🛠️ Technology Stack

- **Backend**: Flask (Python Web Framework)
- **Database**: SQLite with MySQLdb compatibility layer
- **Authentication**: Flask-Login
- **Frontend**: HTML5, CSS3, JavaScript
- **UI Framework**: Custom professional design with FontAwesome icons
- **Security**: Werkzeug for password hashing

## 📋 System Requirements

- Python 3.8+
- pip package manager
- Modern web browser

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/ASHU-KUMAR11/course_management.git
cd course_management
```

### 2. Set Up Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
python app.py
```

### 5. Access the Application
Open your browser and navigate to: `http://localhost:8080`

## 📊 Database Schema

### Users Table
- `user_id` (Primary Key)
- `username` (Unique)
- `email` (Unique)
- `password_hash`
- `role` (Student/Instructor/Admin)
- `phone`
- `created_at`

### Courses Table
- `course_id` (Primary Key)
- `course_code` (Unique)
- `course_name`
- `description`
- `credits`
- `instructor_id` (Foreign Key)
- `department`
- `status`
- `start_date`
- `end_date`
- `max_students`
- `created_at`

### Enrollments Table
- `enrollment_id` (Primary Key)
- `student_id` (Foreign Key)
- `course_id` (Foreign Key)
- `enrollment_date`

### Assignments Table
- `assignment_id` (Primary Key)
- `course_id` (Foreign Key)
- `title`
- `description`
- `assignment_type`
- `max_points`
- `due_date`
- `is_published`

## 🎯 Features Overview

### For Students
- **Course Discovery**: Browse and search available courses
- **Easy Enrollment**: One-click course enrollment
- **Progress Tracking**: View enrolled courses and assignments
- **Professional Dashboard**: Personalized learning overview

### For Instructors
- **Course Creation**: Professional course creation forms
- **Student Management**: View and manage enrolled students
- **Content Control**: Create and manage assignments
- **Analytics Dashboard**: Track course performance

### For Administrators
- **User Management**: Complete user administration
- **System Overview**: Real-time statistics and analytics
- **Course Oversight**: Monitor all system courses
- **Security Control**: Manage permissions and access

## 🔧 Configuration

The application uses SQLite database by default. Database configuration can be modified in `app.py`:

```python
# Database configuration
DATABASE = 'cms.db'
```

## 🎨 UI Design Features

- **Professional White Theme**: Clean, modern design
- **Responsive Layout**: Works on desktop, tablet, and mobile
- **Interactive Elements**: Hover effects, transitions, and animations
- **Accessibility**: Semantic HTML and ARIA labels
- **Performance**: Optimized CSS and minimal JavaScript

## 📱 Mobile Responsiveness

The application is fully responsive and works seamlessly on:
- Desktop computers (1200px+)
- Tablets (768px - 1199px)
- Mobile devices (320px - 767px)

## 🔒 Security Considerations

- Password hashing with Werkzeug
- Session management with Flask-Login
- Role-based access control
- Input validation and sanitization
- CSRF protection ready

## 🚀 Deployment

### Development
```bash
python app.py
```

### Production
Consider using a WSGI server like Gunicorn:
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8080 app:app
```

## 📈 Future Enhancements

- [ ] Email notifications
- [ ] File upload capabilities
- [ ] Advanced analytics
- [ ] API endpoints
- [ ] Multi-language support
- [ ] Payment integration
- [ ] Certificate generation

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👥 Authors

- **Ashu Kumar** - *Initial work* - [ASHU-KUMAR11](https://github.com/ASHU-KUMAR11)

## 🙏 Acknowledgments

- Flask framework and community
- FontAwesome for icons
- Modern CSS techniques and best practices
- Educational platforms for design inspiration

## 📞 Support

For support, please open an issue on GitHub or contact the project maintainer.

---

**Course Management System** - Empowering education through technology 🎓

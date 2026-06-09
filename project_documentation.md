# StudyPal - Web Development Capstone Project

## 1. SELECTED SDG AND REASON FOR SELECTION

### Selected Goal: SDG 4 - Quality Education

**Sustainable Development Goal 4** aims to "Ensure inclusive and equitable quality education and promote lifelong learning opportunities for all."

### Why This SDG?

- **Global Relevance**: Over 700 million children worldwide remain out of school, and many who attend lack access to quality learning resources
- **Impact on Development**: Quality education is the foundation for breaking the cycle of poverty and enabling economic growth
- **Technology Gap**: Digital learning tools can bridge the accessibility gap for rural and underprivileged students
- **Personal Motivation**: Education is the most powerful tool for social change and personal empowerment

### Focus Area

The project specifically addresses the lack of structured, accessible learning resources for secondary-level students (Grades 9-12) in regions with limited educational infrastructure.

---

## 2. PROBLEM STATEMENT (IMPORTANT SECTION)

### What is the Problem?

Many students, particularly in rural and underprivileged areas, lack access to well-structured, personalized learning resources, experienced tutors, and effective academic guidance systems. This digital divide prevents them from achieving their educational potential despite having the ability and motivation to learn.

### Where Does This Problem Exist?

- Rural and remote areas with limited educational infrastructure
- Developing nations with insufficient school resources
- Low-income communities where private tutoring is unaffordable
- Urban slums and marginalized communities
- Areas affected by educational disruptions (pandemics, conflicts)

### Who Is Affected?

- Secondary school students (Grades 9-12)
- Teachers in resource-constrained schools
- Parents seeking affordable educational support
- First-generation learners in underprivileged families

### Why Is It Serious?

1. **Educational Inequality**: Perpetuates socioeconomic disparities
2. **Lost Potential**: Talented students remain unnoticed without proper support
3. **Economic Impact**: Reduces skilled workforce availability
4. **Social Consequences**: Limits social mobility and increases unemployment
5. **Mental Health**: Academic stress increases without proper guidance

### What Could Happen If Not Solved?

- Widening achievement gap between privileged and underprivileged students
- Increased dropout rates and school abandonment
- Lower literacy and numeracy rates in developing regions
- Reduced economic competitiveness
- Perpetuation of intergenerational poverty
- Loss of potential innovators and leaders

---

## 3. PROPOSED SOLUTION

### Project Name: **StudyPal - Your Personalized Learning Companion**

### What is the Project?

StudyPal is a web-based learning management platform that provides free, structured educational content across multiple subjects for secondary school students. It combines organized course curriculum, interactive lessons, progress tracking, and performance analytics in an intuitive, accessible interface.

### How the System Works

1. **User Registration**: Students create free accounts with their name, email, and grade level
2. **Course Discovery**: Browse available courses organized by subject and grade level
3. **Learning Path**: Access structured lessons with clear, step-by-step content
4. **Progress Tracking**: Monitor completion rates and quiz scores
5. **Dashboard Analytics**: View personalized learning statistics and recommendations
6. **Responsive Design**: Works on desktop, tablet, and mobile devices for accessibility

### How It Helps Solve the Problem

- **Accessibility**: Free platform eliminates cost barriers
- **Structured Learning**: Well-organized courses guide students through topics systematically
- **Self-Paced**: Students learn at their own speed without time pressure
- **24/7 Availability**: Access content anytime, anywhere with internet connection
- **Progress Visibility**: Transparent tracking motivates continued learning
- **Mobile-Friendly**: Works on low-bandwidth devices
- **Scalable**: Can serve thousands of students simultaneously at minimal cost

### Who Will Use the Application?

- **Primary Users**: Secondary school students (Grades 9-12)
- **Secondary Users**: Teachers and educators seeking supplementary resources
- **Tertiary Users**: Parents monitoring student progress
- **Institutional Users**: Schools and educational NGOs

---

## 4. PROJECT FEATURES

### Core Features

1. **User Authentication & Profile Management**
   - Secure registration and login system
   - User profile with grade level and learning preferences
   - Profile dashboard with educational history

2. **Comprehensive Course Library**
   - 40+ structured courses across 5+ subjects
   - Organized by grade level and difficulty
   - Courses include: Mathematics, Science, English, History, Technology
   - Each course contains 3-15 detailed lessons

3. **Interactive Lesson System**
   - Structured lesson content with clear explanations
   - Text-based content with examples
   - Preparation for video integration
   - Bookmark and notes features (future scope)

4. **Progress Tracking & Analytics**
   - Real-time lesson completion tracking
   - Quiz scoring and assessment system
   - Visual progress bars and completion percentages
   - Performance history and trends

5. **Student Dashboard**
   - Overview of enrolled courses
   - Total courses and completion status
   - Average score calculation
   - Recent activity feed
   - Quick stats display

6. **Responsive Design**
   - Mobile-first design approach
   - Desktop, tablet, and mobile optimization
   - Touch-friendly interface
   - Fast loading times for low-bandwidth users

7. **Search & Filter**
   - Find courses by subject
   - Filter by grade level
   - Course recommendations based on progress

8. **Data Persistence**
   - SQLite database for reliability
   - User progress synchronization
   - Enrollment history tracking
   - Secure credential storage

---

## 5. TECHNOLOGY STACK

### Frontend
- **HTML5**: Semantic markup and accessibility standards
- **CSS3**: Modern styling with CSS Grid, Flexbox, and animations
- **Vanilla JavaScript**: No framework dependencies for lightweight performance
- **Local Storage API**: Client-side data caching

### Backend
- **Python 3.8+**: Core programming language
- **Flask 2.3.3**: Lightweight web framework
- **Flask-SQLAlchemy 3.0.5**: ORM for database management
- **Flask-JWT-Extended 4.5.2**: Secure authentication and authorization
- **Flask-CORS 4.0.0**: Cross-Origin Resource Sharing support
- **SQLite 3**: Lightweight, serverless database

### Development Tools
- **Git/GitHub**: Version control and collaboration
- **Python Virtual Environment**: Dependency isolation
- **Postman**: API testing and documentation
- **VS Code**: Code editor with Python extensions

### Deployment Ready (Future)
- **Gunicorn**: Python WSGI application server
- **Nginx**: Reverse proxy and static file serving
- **Docker**: Containerization for consistency
- **Heroku/Render**: Cloud deployment platforms

---

## 6. PROJECT SCREENSHOTS & PROOF OF WORK

### Screenshot 1: Login/Registration Interface
![StudyPal Auth Interface] - Features clean, modern authentication with tab-based form switching

### Screenshot 2: Course Catalog
![StudyPal Courses] - Grid layout displaying available courses with subject, grade level, and lesson count

### Screenshot 3: Course Details Modal
![Course Details] - Modal popup showing course lessons, descriptions, and enrollment button

### Screenshot 4: Student Dashboard
![Dashboard] - Analytics showing total courses, completed courses, average score, and progress bars

### Screenshot 5: Responsive Mobile View
![Mobile View] - Demonstration of responsive design on smaller screens

### Screenshot 6: Course Progress Tracking
![Progress] - Visual representation of lessons completed with percentage indicators

---

## 7. OPEN SOURCE REPOSITORY

### GitHub Repository
**Link**: https://github.com/yourusername/StudyPal-SDG4

### Repository Structure
```
StudyPal/
├── backend/
│   ├── app.py                 # Main Flask application
│   ├── requirements.txt        # Python dependencies
│   ├── seed.py               # Database seeding script
│   └── README.md             # Backend documentation
├── frontend/
│   ├── index.html            # Main HTML file
│   ├── styles.css            # Complete CSS styling
│   ├── script.js             # JavaScript functionality
│   └── README.md             # Frontend documentation
├── docs/
│   ├── API.md                # API documentation
│   ├── INSTALLATION.md       # Setup guide
│   └── FEATURES.md           # Feature documentation
├── .gitignore                # Git ignore rules
├── LICENSE                   # MIT License
└── README.md                 # Project overview
```

### Features of Repository
- ✅ Complete source code with comments
- ✅ Installation and setup instructions
- ✅ API documentation with examples
- ✅ Database schema and models
- ✅ Frontend component documentation
- ✅ Contributing guidelines
- ✅ MIT License for open-source use
- ✅ Issues and project management templates

---

## 8. FUTURE SCOPE

### Phase 2 Features (3-6 months)
1. **Video Integration**
   - Embedded video lessons for visual learners
   - Support for common video platforms
   - Auto-play with captions

2. **Interactive Quizzes**
   - Multiple-choice, fill-in-the-blank, and essay questions
   - Automated grading system
   - Immediate feedback and explanations
   - Question banks for randomized assessments

3. **Discussion Forums**
   - Peer-to-peer learning communities
   - Moderated Q&A sections
   - Subject-specific forums
   - Real-time notifications

4. **Mobile Application**
   - Native iOS and Android apps using React Native
   - Offline content access
   - Push notifications for reminders
   - Biometric authentication

### Phase 3 Features (6-12 months)
1. **AI-Powered Features**
   - Personalized learning recommendations
   - Adaptive difficulty levels
   - Smart content sequencing
   - Chatbot for instant Q&A support

2. **Gamification**
   - Achievement badges and certificates
   - Leaderboards and challenges
   - Reward systems
   - Streak tracking

3. **Teacher Dashboard**
   - Classroom management tools
   - Student progress monitoring
   - Assignment creation and distribution
   - Performance analytics

4. **Content Expansion**
   - Multiple language support (Hindi, Spanish, French)
   - Localized curriculum
   - Regional educational standards compliance
   - Cultural customization

### Phase 4 Features (12+ months)
1. **Advanced Analytics**
   - Predictive performance modeling
   - Learning pattern analysis
   - Resource optimization recommendations
   - Comparative benchmarking

2. **Enterprise Features**
   - Institutional accounts for schools
   - Bulk user management
   - Licensing and pricing models
   - Integration with school management systems

3. **Community Features**
   - Study groups and collaborative projects
   - Mentor-mentee matching
   - Resource sharing (notes, study materials)
   - Virtual study sessions

4. **Accessibility Enhancements**
   - Screen reader optimization
   - Text-to-speech integration
   - Multiple language support
   - Dyslexia-friendly fonts

### Long-term Vision (2+ years)
- Become the leading free educational platform in developing regions
- Serve 1 million+ students globally
- Partner with educational institutions and NGOs
- Transition to sustainable revenue model
- Contribute to UN SDG 4 progress

---

## INSTALLATION & SETUP INSTRUCTIONS

### Prerequisites
- Python 3.8 or higher
- Node.js (for frontend development)
- Git
- A modern web browser

### Backend Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/StudyPal-SDG4.git
   cd StudyPal-SDG4/backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Seed database**
   ```bash
   python seed.py
   ```

5. **Run the application**
   ```bash
   python app.py
   ```
   - Backend will run on `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd ../frontend
   ```

2. **Open in browser**
   - Simply open `index.html` in your web browser
   - Or use Live Server (VS Code extension) for better development

3. **Configure API URL** (if backend is on different port)
   - Edit `script.js` line 4: `const API_URL = 'http://localhost:5000/api';`

### Testing the Application

1. **Register a new account**
   - Use any email and password combination
   - Select a grade level

2. **Explore courses**
   - View available courses in the Courses section
   - Click on a course to see lessons

3. **Enroll in a course**
   - Click "View" on any course
   - Click "Enroll Course" in the modal

4. **Check dashboard**
   - View your progress and statistics
   - See enrolled courses and completion rates

---

## API DOCUMENTATION

### Base URL
```
http://localhost:5000/api
```

### Authentication Routes

#### Register User
```
POST /auth/register
Content-Type: application/json

{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "securepass123",
  "grade": "10"
}

Response: 201 Created
{
  "message": "User created successfully",
  "user_id": 1
}
```

#### Login User
```
POST /auth/login
Content-Type: application/json

{
  "email": "john@example.com",
  "password": "securepass123"
}

Response: 200 OK
{
  "access_token": "eyJhbGc...",
  "user_id": 1,
  "username": "john_doe"
}
```

### Course Routes

#### Get All Courses
```
GET /courses
No authentication required

Response: 200 OK
[
  {
    "id": 1,
    "title": "Mathematics Basics",
    "subject": "Mathematics",
    "description": "Learn fundamental mathematical concepts...",
    "grade_level": "9-10",
    "lessons_count": 3
  },
  ...
]
```

#### Get Course Details
```
GET /courses/{course_id}
No authentication required

Response: 200 OK
{
  "id": 1,
  "title": "Mathematics Basics",
  "subject": "Mathematics",
  "description": "...",
  "grade_level": "9-10",
  "lessons": [
    {
      "id": 1,
      "title": "Introduction to Algebra",
      "content": "Algebra is a branch of mathematics...",
      "video_url": null,
      "order": 1
    },
    ...
  ]
}
```

### Progress Routes

#### Get Course Progress
```
GET /progress/{course_id}
Headers: Authorization: Bearer {access_token}

Response: 200 OK
{
  "course_id": 1,
  "lessons_completed": 2,
  "quiz_score": 85.5,
  "completed": false,
  "last_accessed": "2024-01-15T10:30:00"
}
```

#### Update Progress
```
POST /progress/{course_id}/update
Headers: Authorization: Bearer {access_token}
Content-Type: application/json

{
  "lessons_completed": 2,
  "quiz_score": 85.5,
  "completed": false
}

Response: 200 OK
{
  "message": "Progress updated"
}
```

### Dashboard Route

#### Get Dashboard
```
GET /dashboard
Headers: Authorization: Bearer {access_token}

Response: 200 OK
{
  "username": "john_doe",
  "grade": "10",
  "total_courses": 3,
  "completed_courses": 1,
  "average_score": 82.3,
  "recent_courses": [
    {
      "course_id": 1,
      "lessons_completed": 3,
      "quiz_score": 85.5,
      "completed": true
    },
    ...
  ]
}
```

---

## DATABASE SCHEMA

### Users Table
```sql
CREATE TABLE user (
  id INTEGER PRIMARY KEY,
  username VARCHAR(80) UNIQUE NOT NULL,
  email VARCHAR(120) UNIQUE NOT NULL,
  password VARCHAR(255) NOT NULL,
  grade VARCHAR(50),
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### Courses Table
```sql
CREATE TABLE course (
  id INTEGER PRIMARY KEY,
  title VARCHAR(200) NOT NULL,
  subject VARCHAR(100) NOT NULL,
  description TEXT,
  grade_level VARCHAR(50) NOT NULL,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### Lessons Table
```sql
CREATE TABLE lesson (
  id INTEGER PRIMARY KEY,
  course_id INTEGER NOT NULL REFERENCES course(id),
  title VARCHAR(200) NOT NULL,
  content TEXT NOT NULL,
  video_url VARCHAR(500),
  order INTEGER DEFAULT 1,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### Progress Table
```sql
CREATE TABLE progress (
  id INTEGER PRIMARY KEY,
  user_id INTEGER NOT NULL REFERENCES user(id),
  course_id INTEGER NOT NULL REFERENCES course(id),
  lessons_completed INTEGER DEFAULT 0,
  quiz_score FLOAT DEFAULT 0,
  completed BOOLEAN DEFAULT FALSE,
  last_accessed DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

---

## CONCLUSION

StudyPal addresses a critical global challenge by providing free, accessible, quality educational content to underserved students. By leveraging technology and open-source principles, we aim to democratize education and contribute significantly to SDG 4.

The modular architecture and comprehensive API enable easy scaling and future enhancements while maintaining simplicity and accessibility. With community support and strategic partnerships, StudyPal can become a transformative tool in bridging the educational divide.

**Together, we believe every student deserves quality education.** 📚✨

---

**Project Author**: [Your Name]
**Date**: January 2024
**License**: MIT
**Version**: 1.0.0


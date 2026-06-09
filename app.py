from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
import os

app = Flask(__name__)

# Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///studypal.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = 'your-secret-key-change-this'
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(days=30)

# Initialize extensions
db = SQLAlchemy(app)
jwt = JWTManager(app)
CORS(app)

# ===================== DATABASE MODELS =====================

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    grade = db.Column(db.String(50), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    progress = db.relationship('Progress', backref='student', lazy=True)

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password, password)

class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    subject = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=True)
    grade_level = db.Column(db.String(50), nullable=False)
    lessons = db.relationship('Lesson', backref='course', lazy=True, cascade='all, delete-orphan')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Lesson(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.Integer, db.ForeignKey('course.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    video_url = db.Column(db.String(500), nullable=True)
    order = db.Column(db.Integer, default=1)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Progress(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    course_id = db.Column(db.Integer, db.ForeignKey('course.id'), nullable=False)
    lessons_completed = db.Column(db.Integer, default=0)
    quiz_score = db.Column(db.Float, default=0)
    completed = db.Column(db.Boolean, default=False)
    last_accessed = db.Column(db.DateTime, default=datetime.utcnow)
    course = db.relationship('Course', backref='progress_records')

# ===================== AUTHENTICATION ROUTES =====================

@app.route('/api/auth/register', methods=['POST'])
def register():
    data = request.get_json()
    
    if not data.get('username') or not data.get('email') or not data.get('password'):
        return jsonify({'message': 'Missing required fields'}), 400
    
    if User.query.filter_by(username=data['username']).first():
        return jsonify({'message': 'Username already exists'}), 409
    
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'message': 'Email already exists'}), 409
    
    user = User(
        username=data['username'],
        email=data['email'],
        grade=data.get('grade', 'Unknown')
    )
    user.set_password(data['password'])
    
    db.session.add(user)
    db.session.commit()
    
    access_token = create_access_token(identity=user.id)
    return jsonify({
        'token': access_token,
        'user': {
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'grade': user.grade
        }
    }), 201

@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    
    user = User.query.filter_by(email=data.get('email')).first()
    
    if not user or not user.check_password(data.get('password')):
        return jsonify({'message': 'Invalid credentials'}), 401
    
    access_token = create_access_token(identity=user.id)
    return jsonify({
        'token': access_token,
        'user': {
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'grade': user.grade
        }
    }), 200

# ===================== COURSE ROUTES =====================

@app.route('/api/courses', methods=['GET'])
def get_courses():
    courses = Course.query.all()
    return jsonify([{
        'id': c.id,
        'title': c.title,
        'subject': c.subject,
        'description': c.description,
        'grade_level': c.grade_level,
        'lessons_count': len(c.lessons)
    } for c in courses]), 200

@app.route('/api/courses/<int:course_id>', methods=['GET'])
def get_course(course_id):
    course = Course.query.get_or_404(course_id)
    return jsonify({
        'id': course.id,
        'title': course.title,
        'subject': course.subject,
        'description': course.description,
        'grade_level': course.grade_level,
        'lessons': [{
            'id': l.id,
            'title': l.title,
            'content': l.content,
            'video_url': l.video_url,
            'order': l.order
        } for l in course.lessons]
    }), 200

@app.route('/api/courses', methods=['POST'])
@jwt_required()
def create_course():
    data = request.get_json()
    course = Course(
        title=data['title'],
        subject=data['subject'],
        description=data.get('description'),
        grade_level=data['grade_level']
    )
    db.session.add(course)
    db.session.commit()
    return jsonify({'message': 'Course created', 'course_id': course.id}), 201

# ===================== PROGRESS ROUTES =====================

@app.route('/api/progress/<int:course_id>', methods=['GET'])
@jwt_required()
def get_progress(course_id):
    user_id = get_jwt_identity()
    progress = Progress.query.filter_by(user_id=user_id, course_id=course_id).first()
    
    if not progress:
        return jsonify({'error': 'No progress found'}), 404
    
    return jsonify({
        'course_id': progress.course_id,
        'lessons_completed': progress.lessons_completed,
        'quiz_score': progress.quiz_score,
        'completed': progress.completed,
        'last_accessed': progress.last_accessed.isoformat()
    }), 200

@app.route('/api/progress/<int:course_id>/update', methods=['POST'])
@jwt_required()
def update_progress(course_id):
    user_id = get_jwt_identity()
    data = request.get_json()
    
    progress = Progress.query.filter_by(user_id=user_id, course_id=course_id).first()
    
    if not progress:
        progress = Progress(user_id=user_id, course_id=course_id)
        db.session.add(progress)
    
    progress.lessons_completed = data.get('lessons_completed', progress.lessons_completed)
    progress.quiz_score = data.get('quiz_score', progress.quiz_score)
    progress.completed = data.get('completed', progress.completed)
    progress.last_accessed = datetime.utcnow()
    
    db.session.commit()
    return jsonify({'message': 'Progress updated'}), 200

@app.route('/api/dashboard', methods=['GET'])
@jwt_required()
def get_dashboard():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    progresses = Progress.query.filter_by(user_id=user_id).all()
    
    recent_courses = []
    for p in progresses[-5:]:
        course = Course.query.get(p.course_id)
        if course:
            recent_courses.append({
                'id': course.id,
                'title': course.title,
                'subject': course.subject,
                'description': course.description,
                'grade_level': course.grade_level,
                'lessons_completed': p.lessons_completed,
                'quiz_score': p.quiz_score,
                'completed': p.completed
            })
    
    return jsonify({
        'username': user.username,
        'grade': user.grade,
        'total_courses': len(progresses),
        'completed_courses': sum(1 for p in progresses if p.completed),
        'average_score': sum(p.quiz_score for p in progresses) / len(progresses) if progresses else 0,
        'recent_courses': recent_courses
    }), 200

@app.route('/api/enroll/<int:course_id>', methods=['POST'])
@jwt_required()
def enroll_course(course_id):
    user_id = get_jwt_identity()
    
    # Check if course exists
    course = Course.query.get(course_id)
    if not course:
        return jsonify({'message': 'Course not found'}), 404
    
    # Check if already enrolled
    existing_progress = Progress.query.filter_by(user_id=user_id, course_id=course_id).first()
    if existing_progress:
        return jsonify({'message': 'Already enrolled in this course'}), 409
    
    # Create new progress entry
    progress = Progress(user_id=user_id, course_id=course_id)
    db.session.add(progress)
    db.session.commit()
    
    return jsonify({'message': 'Successfully enrolled in course'}), 201

@app.route('/api/serve-html', methods=['GET'])
def serve_html():
    """Serve the index.html file"""
    with open('index.html', 'r', encoding='utf-8') as f:
        return f.read()

@app.route('/', methods=['GET'])
def index():
    """Serve the index.html file"""
    with open('index.html', 'r', encoding='utf-8') as f:
        return f.read()

# ===================== ERROR HANDLERS =====================

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Resource not found'}), 404

@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)

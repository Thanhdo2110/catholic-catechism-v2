from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    display_name = db.Column(db.String(120))
    is_admin = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Lesson(db.Model):
    __tablename__ = 'lessons'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    slug = db.Column(db.String(255))
    content = db.Column(db.Text)
    source = db.Column(db.String(64))
    source_ref = db.Column(db.String(64))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class CCCParagraph(db.Model):
    __tablename__ = 'ccc_paragraphs'
    id = db.Column(db.Integer, primary_key=True)
    para_number = db.Column(db.Integer, unique=True, nullable=False)
    text_vi = db.Column(db.Text)
    text_en = db.Column(db.Text)

class BibleBook(db.Model):
    __tablename__ = 'bible_books'
    id = db.Column(db.Integer, primary_key=True)
    name_vi = db.Column(db.String(120), nullable=False)
    name_en = db.Column(db.String(120), nullable=False)
    testament = db.Column(db.String(2))
    book_order = db.Column(db.Integer)

class BibleVerse(db.Model):
    __tablename__ = 'bible_verses'
    id = db.Column(db.Integer, primary_key=True)
    book_id = db.Column(db.Integer, db.ForeignKey('bible_books.id'), nullable=False)
    chapter = db.Column(db.Integer, nullable=False)
    verse = db.Column(db.Integer, nullable=False)
    text_vi = db.Column(db.Text)
    text_en = db.Column(db.Text)
    book = db.relationship('BibleBook')

class Quiz(db.Model):
    __tablename__ = 'quizzes'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255))
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Question(db.Model):
    __tablename__ = 'questions'
    id = db.Column(db.Integer, primary_key=True)
    quiz_id = db.Column(db.Integer, db.ForeignKey('quizzes.id'))
    text = db.Column(db.Text)
    question_type = db.Column(db.String(32), default='mcq')
    quiz = db.relationship('Quiz', backref='questions')

class Choice(db.Model):
    __tablename__ = 'choices'
    id = db.Column(db.Integer, primary_key=True)
    question_id = db.Column(db.Integer, db.ForeignKey('questions.id'))
    text = db.Column(db.Text)
    is_correct = db.Column(db.Boolean, default=False)
    question = db.relationship('Question', backref='choices')

class Flashcard(db.Model):
    __tablename__ = 'flashcards'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    front = db.Column(db.Text)
    back = db.Column(db.Text)
    box = db.Column(db.Integer, default=1)
    next_review = db.Column(db.Date)
    user = db.relationship('User')

class Bookmark(db.Model):
    __tablename__ = 'bookmarks'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    type = db.Column(db.String(32))
    ref_id = db.Column(db.Integer)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    user = db.relationship('User')

class Note(db.Model):
    __tablename__ = 'notes'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    type = db.Column(db.String(32))
    ref_id = db.Column(db.Integer)
    content = db.Column(db.Text)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    user = db.relationship('User')

class Progress(db.Model):
    __tablename__ = 'progress'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    lesson_id = db.Column(db.Integer, db.ForeignKey('lessons.id'))
    percent = db.Column(db.Integer, default=0)
    streak = db.Column(db.Integer, default=0)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    user = db.relationship('User')
    lesson = db.relationship('Lesson')

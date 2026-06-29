from flask import Blueprint, jsonify, request
from models import db, User, Lesson, BibleVerse, BibleBook, CCCParagraph, Bookmark, Note, Progress, Quiz, Question, Choice, Flashcard
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from datetime import date, timedelta
from flask import current_app, redirect
import os


def get_current_user():
    try:
        uid = get_jwt_identity()
    except Exception:
        return None
    if not uid:
        return None
    return User.query.get(uid)


def require_admin():
    user = get_current_user()
    if not user or not user.is_admin:
        from flask import abort
        abort(403)
    return user

bp = Blueprint('api', __name__)


@bp.route('/health')
def health():
    return jsonify({'status': 'ok'})


@bp.route('/auth/register', methods=['POST'])
def register():
    data = request.json or {}
    email = data.get('email')
    password = data.get('password')
    if not email or not password:
        return jsonify({'msg': 'missing fields'}), 400
    if User.query.filter_by(email=email).first():
        return jsonify({'msg': 'user exists'}), 400
    user = User(email=email, password_hash=generate_password_hash(password))
    db.session.add(user)
    db.session.commit()
    token = create_access_token(identity=user.id)
    return jsonify({'access_token': token})


@bp.route('/auth/login', methods=['POST'])
def login():
    data = request.json or {}
    email = data.get('email')
    password = data.get('password')
    user = User.query.filter_by(email=email).first()
    if not user or not check_password_hash(user.password_hash, password):
        return jsonify({'msg': 'bad credentials'}), 401
    token = create_access_token(identity=user.id)
    return jsonify({'access_token': token})


@bp.route('/lessons')
def lessons():
    items = Lesson.query.limit(100).all()
    return jsonify([{'id': l.id, 'title': l.title, 'slug': l.slug} for l in items])


@bp.route('/ccc/<int:para_number>')
def ccc_paragraph(para_number):
    p = CCCParagraph.query.filter_by(para_number=para_number).first()
    if not p:
        return jsonify({'msg': 'not found'}), 404
    return jsonify({'para_number': p.para_number, 'text_vi': p.text_vi, 'text_en': p.text_en})


@bp.route('/bible/search')
def bible_search():
    q = request.args.get('q', '')
    if not q:
        return jsonify([])
    items = BibleVerse.query.filter(BibleVerse.text_vi.contains(q)).limit(50).all()
    return jsonify([{'book_id': i.book_id, 'chapter': i.chapter, 'verse': i.verse, 'text_vi': i.text_vi} for i in items])


@bp.route('/bible/<int:book_id>/<int:chapter>')
def bible_chapter(book_id, chapter):
    verses = BibleVerse.query.filter_by(book_id=book_id, chapter=chapter).order_by(BibleVerse.verse).all()
    return jsonify([{'verse': v.verse, 'text_vi': v.text_vi, 'text_en': v.text_en} for v in verses])


@bp.route('/bookmark', methods=['POST'])
@jwt_required()
def add_bookmark():
    uid = get_jwt_identity()
    data = request.json or {}
    b = Bookmark(user_id=uid, type=data.get('type'), ref_id=data.get('ref_id'))
    db.session.add(b)
    db.session.commit()
    return jsonify({'id': b.id})


@bp.route('/notes', methods=['POST'])
@jwt_required()
def add_note():
    uid = get_jwt_identity()
    data = request.json or {}
    n = Note(user_id=uid, type=data.get('type'), ref_id=data.get('ref_id'), content=data.get('content'))
    db.session.add(n)
    db.session.commit()
    return jsonify({'id': n.id})


@bp.route('/progress', methods=['POST'])
@jwt_required()
def update_progress():
    uid = get_jwt_identity()
    data = request.json or {}
    lesson_id = data.get('lesson_id')
    percent = int(data.get('percent', 0))
    p = Progress.query.filter_by(user_id=uid, lesson_id=lesson_id).first()
    if not p:
        p = Progress(user_id=uid, lesson_id=lesson_id, percent=percent)
        db.session.add(p)
    else:
        p.percent = percent
    db.session.commit()
    return jsonify({'status': 'ok'})


@bp.route('/me/progress')
@jwt_required()
def my_progress():
    uid = get_jwt_identity()
    items = Progress.query.filter_by(user_id=uid).all()
    return jsonify([{'lesson_id': p.lesson_id, 'percent': p.percent, 'streak': p.streak} for p in items])


# ------------------ Admin endpoints ------------------
@bp.route('/admin/users')
@jwt_required()
def admin_list_users():
    require_admin()
    users = User.query.all()
    return jsonify([{'id':u.id,'email':u.email,'display_name':u.display_name,'is_admin':u.is_admin} for u in users])


@bp.route('/admin/users/<int:user_id>/promote', methods=['POST'])
@jwt_required()
def admin_promote_user(user_id):
    require_admin()
    u = User.query.get_or_404(user_id)
    u.is_admin = True
    db.session.commit()
    return jsonify({'id':u.id,'is_admin':u.is_admin})


@bp.route('/admin/lessons', methods=['POST'])
@jwt_required()
def admin_create_lesson():
    require_admin()
    data = request.json or {}
    l = Lesson(title=data.get('title'), slug=data.get('slug'), content=data.get('content'), source=data.get('source'))
    db.session.add(l)
    db.session.commit()
    return jsonify({'id': l.id})


@bp.route('/admin/bible/upload', methods=['POST'])
@jwt_required()
def admin_upload_bible():
    require_admin()
    data = request.json or {}
    # expect list of {book_name_vi, book_name_en, testament, book_order, verses: [{chapter,verse,text_vi,text_en}]}
    created = 0
    for book in data.get('books', []):
        b = BibleBook(name_vi=book.get('name_vi'), name_en=book.get('name_en'), testament=book.get('testament'), book_order=book.get('book_order'))
        db.session.add(b)
        db.session.flush()
        for v in book.get('verses', []):
            bv = BibleVerse(book_id=b.id, chapter=v.get('chapter'), verse=v.get('verse'), text_vi=v.get('text_vi'), text_en=v.get('text_en'))
            db.session.add(bv)
            created += 1
    db.session.commit()
    return jsonify({'created_verses': created})


@bp.route('/me')
@jwt_required()
def me():
    uid = get_jwt_identity()
    u = User.query.get(uid)
    if not u:
        return jsonify({'msg':'not found'}), 404
    return jsonify({'id':u.id,'email':u.email,'display_name':u.display_name,'is_admin':u.is_admin})


# ------------------ OAuth (social login) ------------------
@bp.route('/auth/google')
def auth_google():
    oauth = current_app.oauth
    if not oauth or 'google' not in oauth._clients:
        return jsonify({'msg':'google oauth not configured'}), 400
    redirect_uri = os.environ.get('FRONTEND_URL','http://localhost:3000') + '/?auth=google'
    return oauth.google.authorize_redirect(redirect_uri)


@bp.route('/auth/google/callback')
def auth_google_cb():
    oauth = current_app.oauth
    token = oauth.google.authorize_access_token()
    userinfo = oauth.google.get('userinfo').json()
    email = userinfo.get('email')
    name = userinfo.get('name')
    if not email:
        return jsonify({'msg':'email required'}),400
    user = User.query.filter_by(email=email).first()
    if not user:
        user = User(email=email, password_hash=generate_password_hash(os.urandom(16).hex()), display_name=name)
        db.session.add(user)
        db.session.commit()
    token = create_access_token(identity=user.id)
    frontend = os.environ.get('FRONTEND_URL','http://localhost:3000')
    return redirect(f"{frontend}/?token={token}")


@bp.route('/auth/facebook')
def auth_facebook():
    oauth = current_app.oauth
    if not oauth or 'facebook' not in oauth._clients:
        return jsonify({'msg':'facebook oauth not configured'}), 400
    redirect_uri = os.environ.get('FRONTEND_URL','http://localhost:3000') + '/?auth=facebook'
    return oauth.facebook.authorize_redirect(redirect_uri)


@bp.route('/auth/facebook/callback')
def auth_facebook_cb():
    oauth = current_app.oauth
    token = oauth.facebook.authorize_access_token()
    resp = oauth.facebook.get('me?fields=id,name,email')
    userinfo = resp.json()
    email = userinfo.get('email')
    name = userinfo.get('name')
    if not email:
        return jsonify({'msg':'email required'}),400
    user = User.query.filter_by(email=email).first()
    if not user:
        user = User(email=email, password_hash=generate_password_hash(os.urandom(16).hex()), display_name=name)
        db.session.add(user)
        db.session.commit()
    token = create_access_token(identity=user.id)
    frontend = os.environ.get('FRONTEND_URL','http://localhost:3000')
    return redirect(f"{frontend}/?token={token}")


# ------------------ Quizzes ------------------
@bp.route('/quizzes', methods=['GET', 'POST'])
def quizzes():
    if request.method == 'GET':
        items = Quiz.query.order_by(Quiz.created_at.desc()).all()
        return jsonify([{'id': q.id, 'title': q.title, 'description': q.description} for q in items])
    data = request.json or {}
    q = Quiz(title=data.get('title'), description=data.get('description'))
    db.session.add(q)
    db.session.commit()
    # optionally add questions
    for ques in data.get('questions', []):
        question = Question(quiz_id=q.id, text=ques.get('text'), question_type=ques.get('question_type','mcq'))
        db.session.add(question)
        db.session.flush()
        for ch in ques.get('choices', []):
            choice = Choice(question_id=question.id, text=ch.get('text'), is_correct=bool(ch.get('is_correct', False)))
            db.session.add(choice)
    db.session.commit()
    return jsonify({'id': q.id})


@bp.route('/quizzes/<int:quiz_id>')
def get_quiz(quiz_id):
    q = Quiz.query.get_or_404(quiz_id)
    out = {'id': q.id, 'title': q.title, 'description': q.description, 'questions': []}
    for ques in q.questions:
        out['questions'].append({'id': ques.id, 'text': ques.text, 'type': ques.question_type,
                                 'choices': [{'id': c.id, 'text': c.text} for c in ques.choices]})
    return jsonify(out)


@bp.route('/quizzes/<int:quiz_id>/submit', methods=['POST'])
@jwt_required()
def submit_quiz(quiz_id):
    data = request.json or {}
    answers = data.get('answers', {})  # {question_id: choice_id}
    score = 0
    total = 0
    details = []
    for q in Question.query.filter_by(quiz_id=quiz_id).all():
        total += 1
        selected = answers.get(str(q.id)) or answers.get(q.id)
        correct_choice = next((c for c in q.choices if c.is_correct), None)
        correct_id = correct_choice.id if correct_choice else None
        ok = (str(selected) == str(correct_id))
        if ok:
            score += 1
        details.append({'question_id': q.id, 'selected': selected, 'correct': correct_id, 'ok': ok})
    return jsonify({'score': score, 'total': total, 'details': details})


# ------------------ Flashcards (Leitner) ------------------
@bp.route('/flashcards', methods=['GET', 'POST'])
@jwt_required()
def handle_flashcards():
    uid = get_jwt_identity()
    if request.method == 'GET':
        cards = Flashcard.query.filter_by(user_id=uid).all()
        return jsonify([{'id': c.id, 'front': c.front, 'back': c.back, 'box': c.box, 'next_review': c.next_review.isoformat() if c.next_review else None} for c in cards])
    data = request.json or {}
    c = Flashcard(user_id=uid, front=data.get('front'), back=data.get('back'))
    db.session.add(c)
    db.session.commit()
    return jsonify({'id': c.id})


@bp.route('/flashcards/review', methods=['GET'])
@jwt_required()
def flashcards_review():
    uid = get_jwt_identity()
    today = date.today()
    cards = Flashcard.query.filter(Flashcard.user_id==uid).filter((Flashcard.next_review==None) | (Flashcard.next_review<=today)).limit(50).all()
    return jsonify([{'id': c.id, 'front': c.front, 'back': c.back, 'box': c.box} for c in cards])


@bp.route('/flashcards/<int:card_id>/review', methods=['POST'])
@jwt_required()
def review_flashcard(card_id):
    uid = get_jwt_identity()
    data = request.json or {}
    correct = bool(data.get('correct'))
    c = Flashcard.query.filter_by(id=card_id, user_id=uid).first_or_404()
    # Leitner intervals (days) for boxes 1..5
    intervals = {1:1, 2:2, 3:4, 4:7, 5:15}
    if correct:
        c.box = min(5, (c.box or 1) + 1)
    else:
        c.box = max(1, (c.box or 1) - 1)
    days = intervals.get(c.box, 1)
    c.next_review = date.today() + timedelta(days=days)
    db.session.commit()
    return jsonify({'id': c.id, 'box': c.box, 'next_review': c.next_review.isoformat()})


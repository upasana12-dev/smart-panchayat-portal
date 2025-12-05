import os
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app, send_from_directory, session
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from app import db
from app.models import Complaint, Job, JobApplication, Document, Announcement, Poll, PollOption, Vote

ALLOWED_EXT = set(['png','jpg','jpeg','gif','mp4','mp3','wav','pdf','doc','docx','xls','xlsx'])

main_bp = Blueprint('main', __name__)


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXT


def allowed_mimetype(mimetype):
    if mimetype.startswith('image/') or mimetype.startswith('audio/') or mimetype.startswith('video/'):
        return True
    allowed_docs = {
        'application/pdf',
        'application/msword',
        'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
        'application/vnd.ms-excel',
        'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    }
    return mimetype in allowed_docs


def is_safe_file(file):
    # basic checks: extension + mimetype
    if not file or file.filename == '':
        return False
    if not allowed_file(file.filename):
        return False
    if not allowed_mimetype(file.mimetype or ''):
        return False
    return True


@main_bp.route('/')
def index():
    announcements = Announcement.query.order_by(Announcement.posted_at.desc()).limit(5).all()
    polls = Poll.query.order_by(Poll.created_at.desc()).limit(3).all()
    return render_template('index.html', announcements=announcements, polls=polls)


@main_bp.route('/complaints/new', methods=['GET','POST'])
@login_required
def new_complaint():
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        category = request.form.get('category')
        privacy = request.form.get('privacy', 'public')
        file = request.files.get('media')
        filename = None
        if file and is_safe_file(file):
            # save into per-user folder
            user_folder = os.path.join(current_app.config['UPLOAD_FOLDER'], f'user_{current_user.id}')
            os.makedirs(user_folder, exist_ok=True)
            filename = secure_filename(file.filename)
            stored_path = os.path.join(f'user_{current_user.id}', filename)
            file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], stored_path))
            filename = stored_path
        c = Complaint(user_id=current_user.id, title=title, description=description, category=category, privacy=privacy, media_filename=filename)
        db.session.add(c)
        db.session.commit()
        flash('Complaint submitted', 'success')
        return redirect(url_for('main.index'))
    return render_template('complaint_form.html')


@main_bp.route('/jobs')
def jobs():
    jobs = Job.query.order_by(Job.posted_at.desc()).all()
    return render_template('job_list.html', jobs=jobs)


@main_bp.route('/jobs/<int:job_id>', methods=['GET','POST'])
@login_required
def job_detail(job_id):
    job = Job.query.get_or_404(job_id)
    if request.method == 'POST':
        file = request.files.get('resume')
        filename = None
        if file and is_safe_file(file):
            user_folder = os.path.join(current_app.config['UPLOAD_FOLDER'], f'user_{current_user.id}')
            os.makedirs(user_folder, exist_ok=True)
            filename = secure_filename(file.filename)
            stored_path = os.path.join(f'user_{current_user.id}', filename)
            file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], stored_path))
            filename = stored_path
        app = JobApplication(job_id=job.id, user_id=current_user.id, resume_filename=filename)
        db.session.add(app)
        db.session.commit()
        flash('Applied successfully', 'success')
        return redirect(url_for('main.jobs'))
    return render_template('job_detail.html', job=job)


@main_bp.route('/documents', methods=['GET','POST'])
@login_required
def documents():
    if request.method == 'POST':
        doc_type = request.form.get('doc_type')
        private = bool(request.form.get('private'))
        file = request.files.get('document')
        if file and is_safe_file(file):
            user_folder = os.path.join(current_app.config['UPLOAD_FOLDER'], f'user_{current_user.id}')
            os.makedirs(user_folder, exist_ok=True)
            filename = secure_filename(file.filename)
            stored_path = os.path.join(f'user_{current_user.id}', filename)
            file.save(os.path.join(current_app.config['UPLOAD_FOLDER'], stored_path))
            d = Document(user_id=current_user.id, doc_type=doc_type, filename=stored_path, private=private)
            db.session.add(d)
            db.session.commit()
            flash('Document uploaded', 'success')
            return redirect(url_for('main.documents'))
    docs = Document.query.filter_by(user_id=current_user.id).all()
    return render_template('documents.html', docs=docs)


@main_bp.route('/uploads/<path:filename>')
@login_required
def uploads(filename):
    # find document row matching this stored filename
    from flask import abort
    doc = Document.query.filter_by(filename=filename).first()
    # If the filename corresponds to a Document, enforce privacy
    if doc:
        if doc.private and doc.user_id != current_user.id and not current_user.is_admin():
            abort(403)
        # allowed
        return send_from_directory(current_app.config['UPLOAD_FOLDER'], filename)
    # If not a Document (e.g., media attached to complaint or resume), do a looser check:
    # only allow if file path starts with current user's folder or current user is admin
    if filename.startswith(f'user_{current_user.id}/') or current_user.is_admin():
        return send_from_directory(current_app.config['UPLOAD_FOLDER'], filename)
    abort(403)


@main_bp.route('/polls/<int:poll_id>', methods=['GET','POST'])
@login_required
def poll_view(poll_id):
    poll = Poll.query.get_or_404(poll_id)
    if request.method == 'POST':
        option_id = int(request.form.get('option'))
        # Check whether user already voted
        existing = Vote.query.filter_by(user_id=current_user.id, option_id=option_id).first()
        # Simpler check: ensure user hasn't voted any option for this poll
        if Vote.query.join(PollOption).filter(Vote.user_id==current_user.id, PollOption.poll_id==poll.id).first():
            flash('You have already voted', 'info')
        else:
            v = Vote(option_id=option_id, user_id=current_user.id)
            db.session.add(v)
            db.session.commit()
            flash('Vote recorded', 'success')
        return redirect(url_for('main.poll_view', poll_id=poll.id))
    return render_template('poll.html', poll=poll)


@main_bp.route('/set_language/<lang>')
def set_language(lang):
    session['lang'] = lang
    return redirect(request.referrer or url_for('main.index'))

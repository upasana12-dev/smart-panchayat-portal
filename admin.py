from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app.models import Complaint, Job, JobApplication, Announcement, Poll, PollOption
from app import db

admin_bp = Blueprint('admin', __name__)


def admin_required(func):
    from functools import wraps
    @wraps(func)
    def wrapper(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin():
            flash('Admin access required', 'danger')
            return redirect(url_for('main.index'))
        return func(*args, **kwargs)
    return wrapper


@admin_bp.route('/')
@login_required
@admin_required
def dashboard():
    # Basic analytics
    total_complaints = Complaint.query.count()
    pending = Complaint.query.filter_by(status='Pending').count()
    in_progress = Complaint.query.filter_by(status='In Progress').count()
    resolved = Complaint.query.filter_by(status='Resolved').count()
    jobs = Job.query.count()
    recent_complaints = Complaint.query.order_by(Complaint.created_at.desc()).limit(5).all()
    return render_template('admin/dashboard.html', total_complaints=total_complaints, pending=pending, in_progress=in_progress, resolved=resolved, jobs=jobs, recent_complaints=recent_complaints)


@admin_bp.route('/complaints')
@login_required
@admin_required
def manage_complaints():
    q = request.args.get('q')
    status = request.args.get('status')
    query = Complaint.query
    if status:
        query = query.filter_by(status=status)
    if q:
        query = query.filter(Complaint.title.contains(q) | Complaint.description.contains(q))
    complaints = query.order_by(Complaint.created_at.desc()).all()
    return render_template('admin/complaints.html', complaints=complaints)


@admin_bp.route('/complaints/<int:complaint_id>', methods=['GET','POST'])
@login_required
@admin_required
def complaint_detail(complaint_id):
    c = Complaint.query.get_or_404(complaint_id)
    if request.method == 'POST':
        status = request.form.get('status')
        c.status = status
        db.session.commit()
        flash('Complaint status updated', 'success')
        return redirect(url_for('admin.complaint_detail', complaint_id=c.id))
    return render_template('admin/complaint_detail.html', complaint=c)


@admin_bp.route('/jobs/new', methods=['GET','POST'])
@login_required
@admin_required
def new_job():
    if request.method == 'POST':
        title = request.form.get('title')
        desc = request.form.get('description')
        j = Job(title=title, description=desc)
        db.session.add(j)
        db.session.commit()
        flash('Job posted', 'success')
        return redirect(url_for('admin.new_job'))
    return render_template('admin/new_job.html')


@admin_bp.route('/jobs')
@login_required
@admin_required
def manage_jobs():
    jobs = Job.query.order_by(Job.posted_at.desc()).all()
    return render_template('admin/jobs.html', jobs=jobs)


@admin_bp.route('/jobs/<int:job_id>/applications', methods=['GET','POST'])
@login_required
@admin_required
def job_applications(job_id):
    job = Job.query.get_or_404(job_id)
    if request.method == 'POST':
        app_id = int(request.form.get('application_id'))
        status = request.form.get('status')
        application = JobApplication.query.get_or_404(app_id)
        application.status = status
        db.session.commit()
        flash('Application status updated', 'success')
        return redirect(url_for('admin.job_applications', job_id=job.id))
    apps = JobApplication.query.filter_by(job_id=job.id).order_by(JobApplication.applied_at.desc()).all()
    return render_template('admin/job_applications.html', job=job, applications=apps)


@admin_bp.route('/announcements/new', methods=['GET','POST'])
@login_required
@admin_required
def new_announcement():
    if request.method == 'POST':
        title = request.form.get('title')
        content = request.form.get('content')
        a = Announcement(title=title, content=content)
        db.session.add(a)
        db.session.commit()
        flash('Announcement posted', 'success')
        return redirect(url_for('admin.new_announcement'))
    return render_template('admin/new_announcement.html')


@admin_bp.route('/announcements')
@login_required
@admin_required
def manage_announcements():
    anns = Announcement.query.order_by(Announcement.posted_at.desc()).all()
    return render_template('admin/announcements.html', announcements=anns)


@admin_bp.route('/polls/new', methods=['GET','POST'])
@login_required
@admin_required
def new_poll():
    if request.method == 'POST':
        question = request.form.get('question')
        options = [o.strip() for o in request.form.get('options').split('\n') if o.strip()]
        p = Poll(question=question)
        for opt in options:
            p.options.append(PollOption(text=opt))
        db.session.add(p)
        db.session.commit()
        flash('Poll created', 'success')
        return redirect(url_for('admin.new_poll'))
    return render_template('admin/new_poll.html')


@admin_bp.route('/polls')
@login_required
@admin_required
def manage_polls():
    polls = Poll.query.order_by(Poll.created_at.desc()).all()
    return render_template('admin/polls.html', polls=polls)


@admin_bp.route('/polls/<int:poll_id>/results')
@login_required
@admin_required
def poll_results(poll_id):
    poll = Poll.query.get_or_404(poll_id)
    # compute counts
    results = []
    total_votes = 0
    for opt in poll.options:
        cnt = len(opt.votes)
        total_votes += cnt
        results.append({'option': opt, 'count': cnt})
    return render_template('admin/poll_results.html', poll=poll, results=results, total_votes=total_votes)

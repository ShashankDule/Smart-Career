from flask import Blueprint, render_template
from flask_login import current_user, login_required
from .models import Job, Application, User
from .ats import analyze
bp=Blueprint("main",__name__)
@bp.get("/")
def index(): return render_template("home.html")
@bp.get("/dashboard")
@login_required
def dashboard():
    if current_user.role in ("placement","admin"):
        return render_template("placement.html",users_count=User.query.filter_by(role="student").count(),apps_count=Application.query.count())
    r=current_user.resume; fields=[r.full_name,r.phone,r.target_role,r.summary,r.education,r.skills,r.projects]
    completion=round(sum(bool(x and x.strip()) for x in fields)/len(fields)*100)
    apps=Application.query.filter_by(user_id=current_user.id).all()
    return render_template("dashboard.html",resume=r,completion=completion,apps=apps,jobs_count=Job.query.count(),ats_score=analyze(r)["score"])

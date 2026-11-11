from flask import Blueprint, render_template, request, abort, url_for
from flask_login import login_required, current_user
from sqlalchemy import or_
from .models import User, Resume

bp=Blueprint("admin",__name__)

def require_admin():
    if current_user.role != "admin": abort(403)

@bp.get("/students")
@login_required
def students():
    require_admin()
    q=request.args.get("q","").strip()
    query=User.query.filter_by(role="student")
    if q:
        query=query.filter(or_(User.email.ilike(f"%{q}%"),User.resume.has(Resume.full_name.ilike(f"%{q}%"))))
    page=max(1,request.args.get("page",1,type=int))
    total=query.count(); students=query.order_by(User.created_at.desc()).offset((page-1)*50).limit(50).all()
    return render_template("admin_students.html",students=students,q=q,page=page,total=total,pages=max(1,(total+49)//50))

@bp.get("/students/<int:user_id>")
@login_required
def student_resume(user_id):
    require_admin()
    student=User.query.filter_by(id=user_id,role="student").first_or_404()
    return render_template("admin_student_resume.html",student=student,r=student.resume)

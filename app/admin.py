import csv
import io
import secrets
from flask import Blueprint, render_template, request, abort, url_for, make_response, flash, redirect, current_app
from flask_login import login_required, current_user
from sqlalchemy import or_
from . import db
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

@bp.get("/students/export-demo.csv")
@login_required
def export_demo_csv():
    require_admin()
    fields=["email","full_name","phone","city","target_role","summary","education","skills","projects","experience","certifications","template"]
    output=io.StringIO(newline="")
    writer=csv.DictWriter(output,fieldnames=fields)
    writer.writeheader()
    demo_users=User.query.filter(User.role=="student",User.email.like("demo.%@example.test")).order_by(User.email).all()
    for user in demo_users:
        resume=user.resume
        if not resume: continue
        row={field:(getattr(resume,field) if field!="email" else user.email) or "" for field in fields}
        for field,value in row.items():
            if isinstance(value,str) and value.startswith(("=","+","-","@")):
                row[field]="'"+value
        writer.writerow(row)
    response=make_response("\ufeff"+output.getvalue())
    response.headers["Content-Type"]="text/csv; charset=utf-8"
    response.headers["Content-Disposition"]="attachment; filename=smart-career-demo-resumes.csv"
    return response

@bp.post("/students/import-demo.csv")
@login_required
def import_demo_csv():
    require_admin()
    uploaded=request.files.get("file")
    if not uploaded or not uploaded.filename or not uploaded.filename.lower().endswith(".csv"):
        flash("Choose a .csv file to import.","warning")
        return redirect(url_for("admin.students"))
    try:
        text=io.StringIO(uploaded.read().decode("utf-8-sig"),newline="")
        reader=csv.DictReader(text)
        required={"email","full_name"}
        headers={name.strip().lower() for name in (reader.fieldnames or []) if name}
        if not required.issubset(headers):
            flash("CSV needs email and full_name columns. Download the example CSV format from this page.","danger")
            return redirect(url_for("admin.students"))
        aliases={name.strip().lower():name for name in reader.fieldnames if name}
        limits={"full_name":120,"phone":40,"city":100,"target_role":120,"summary":2000,"education":3000,"skills":2000,"projects":4000,"experience":4000,"certifications":2000,"template":40}
        created=updated=skipped=0
        for row_number,row in enumerate(reader,start=2):
            if row_number>1001:
                skipped+=1
                continue
            values={key:(row.get(source) or "").strip() for key,source in aliases.items()}
            email=values.get("email","").lower()
            if not email.startswith("demo.") or not email.endswith("@example.test") or any(ch.isspace() for ch in email):
                skipped+=1
                continue
            if not values.get("full_name") or any(len(values.get(field,""))>limit for field,limit in limits.items()):
                skipped+=1
                continue
            user=User.query.filter_by(email=email).first()
            is_new=user is None
            if is_new:
                user=User(email=email,role="student")
                user.set_password(secrets.token_urlsafe(32))
                db.session.add(user)
                db.session.flush()
            elif user.role!="student":
                skipped+=1
                continue
            resume=user.resume
            if resume is None:
                resume=Resume(user_id=user.id)
                db.session.add(resume)
            for field in limits:
                if field=="template":
                    template=values.get(field,"")
                    resume.template=template if template in {"Modern Professional","ATS Classic","Fresher Resume","Technical Developer","Data Analyst","Business and Management","Academic Resume","Creative Resume"} else "ATS Classic"
                else:
                    value=values.get(field,"")
                    if field=="full_name" and not value.endswith(" (DEMO)"):
                        value=value[:112].rstrip()+" (DEMO)"
                    setattr(resume,field,value)
            if not resume.summary.startswith("SYNTHETIC DEMO PROFILE"):
                resume.summary=("SYNTHETIC DEMO PROFILE — fictional record for demonstration only. " + resume.summary).strip()
            if is_new: created+=1
            else: updated+=1
        db.session.commit()
        flash(f"CSV import complete: {created} created, {updated} updated, {skipped} skipped. Only synthetic demo addresses are accepted.","success")
    except (UnicodeDecodeError,csv.Error) as exc:
        db.session.rollback()
        flash(f"Could not read that CSV file: {exc}","danger")
    except Exception:
        db.session.rollback()
        current_app.logger.exception("Demo CSV import failed")
        flash("Import failed; no CSV changes were saved.","danger")
    return redirect(url_for("admin.students"))

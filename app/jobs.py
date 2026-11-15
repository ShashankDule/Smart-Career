from flask import Blueprint, render_template, request, redirect, url_for, flash, Response
from flask_login import current_user, login_required
from datetime import date
import csv, io
from . import db
from .models import Job, Application
import json, os, urllib.parse, urllib.request
bp=Blueprint("jobs",__name__)
STAGES=["Interested","Resume Prepared","Applied","Application Viewed","Shortlisted","Assessment","Interview Scheduled","Interview Completed","Offer Received","Rejected","Withdrawn"]
@bp.get("/")
@login_required
def index():
    q=request.args.get("q","").strip(); query=Job.query
    if q: query=query.filter((Job.title.ilike(f"%{q}%"))|(Job.location.ilike(f"%{q}%"))|(Job.required_skills.ilike(f"%{q}%")))
    resume=current_user.resume
    skills={x.strip().lower() for x in ((resume.skills if resume else "") or "").split(",") if x.strip()}; results=[]
    for job in query.order_by(Job.created_at.desc()).all():
        req={x.strip().lower() for x in job.required_skills.split(",") if x.strip()}; results.append((job,round(100*len(req&skills)/max(1,len(req))),sorted(req&skills),sorted(req-skills)))
    # Optional Adzuna integration. Credentials are supplied by the operator; demo database jobs remain clearly labelled.
    app_id=os.getenv("ADZUNA_APP_ID"); app_key=os.getenv("ADZUNA_APP_KEY")
    if app_id and app_key:
        term=q or (resume.target_role if resume else "") or "graduate"
        params=urllib.parse.urlencode({"app_id":app_id,"app_key":app_key,"results_per_page":10,"what":term,"content-type":"application/json"})
        country=os.getenv("ADZUNA_COUNTRY","gb")
        try:
            req=urllib.request.Request(f"https://api.adzuna.com/v1/api/jobs/{country}/search/1?{params}",headers={"User-Agent":"SmartCareer/1.0"})
            data=json.loads(urllib.request.urlopen(req,timeout=6).read().decode("utf-8"))
            for item in data.get("results",[]):
                title=item.get("title",""); desc=item.get("description",""); loc=(item.get("location") or {}).get("display_name",""); company=(item.get("company") or {}).get("display_name","Employer")
                req_skills={s.lower() for s in skills if s.lower() in (title+" "+desc).lower()}
                results.append(({"id":None,"title":title,"company":company,"location":loc,"description":desc[:500],"required_skills":", ".join(sorted(req_skills)),"source":"Adzuna","url":item.get("redirect_url","")},round(100*len(req_skills)/max(1,len(skills))),sorted(req_skills),[]))
        except Exception:
            flash("Live job feed could not be reached. Showing available local listings.","warning")
    google_cse_id=os.getenv("GOOGLE_CSE_ID","").strip()
    return render_template("jobs.html",results=results,q=q,google_cse_id=google_cse_id)
@bp.post("/<int:job_id>/apply")
@login_required
def apply(job_id):
    job=Job.query.get_or_404(job_id)
    if not Application.query.filter_by(user_id=current_user.id,job_id=job.id).first():
        db.session.add(Application(user_id=current_user.id,job_id=job.id,company=job.company,title=job.title,url=job.url,status="Interested")); db.session.commit(); flash("Added to your tracker.","success")
    return redirect(url_for("jobs.index"))
@bp.get("/applications")
@login_required
def applications(): return render_template("applications.html",apps=Application.query.filter_by(user_id=current_user.id).order_by(Application.created_at.desc()).all(),stages=STAGES)
@bp.post("/applications/<int:app_id>")
@login_required
def update_application(app_id):
    a=Application.query.filter_by(id=app_id,user_id=current_user.id).first_or_404(); stage=request.form.get("status")
    if stage in STAGES: a.status=stage
    a.notes=request.form.get("notes","")[:3000]; d=request.form.get("interview_date","")
    try: a.interview_date=date.fromisoformat(d) if d else None
    except ValueError: flash("Interview date was invalid.","warning")
    db.session.commit(); return redirect(url_for("jobs.applications"))
@bp.post("/applications/<int:app_id>/delete")
@login_required
def delete_application(app_id):
    a=Application.query.filter_by(id=app_id,user_id=current_user.id).first_or_404(); db.session.delete(a); db.session.commit(); return redirect(url_for("jobs.applications"))
@bp.get("/applications.csv")
@login_required
def export_csv():
    out=io.StringIO(); w=csv.writer(out); w.writerow(["Company","Role","Status","URL","Notes","Interview date"])
    for a in Application.query.filter_by(user_id=current_user.id).all(): w.writerow([a.company,a.title,a.status,a.url,a.notes,a.interview_date or ""])
    return Response(out.getvalue(),mimetype="text/csv",headers={"Content-Disposition":"attachment; filename=applications.csv"})

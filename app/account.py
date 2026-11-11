import json, os, smtplib
from email.message import EmailMessage
from flask import Blueprint, render_template, redirect, url_for, flash, request, current_app, Response
from flask_login import login_required, current_user, logout_user
from itsdangerous import URLSafeTimedSerializer, BadSignature, SignatureExpired
from . import db
bp=Blueprint("account",__name__)
@bp.get("/")
@login_required
def settings(): return render_template("account.html")
@bp.get("/export.json")
@login_required
def export():
    r=current_user.resume
    data={"email":current_user.email,"created_at":current_user.created_at.isoformat(),"resume":{k:getattr(r,k) for k in ["full_name","phone","city","target_role","linkedin","github","portfolio","summary","education","skills","projects","experience","certifications","template"]},"applications":[{"company":a.company,"title":a.title,"url":a.url,"status":a.status,"notes":a.notes,"interview_date":a.interview_date.isoformat() if a.interview_date else None} for a in current_user.applications]}
    return Response(json.dumps(data,ensure_ascii=False,indent=2),mimetype="application/json",headers={"Content-Disposition":"attachment; filename=smart-career-data.json"})
@bp.post("/delete")
@login_required
def delete():
    if request.form.get("confirm") != "DELETE":
        flash("Type DELETE exactly to confirm account deletion.","warning"); return redirect(url_for("account.settings"))
    user=current_user; logout_user(); db.session.delete(user); db.session.commit(); flash("Your account and linked resume/application records were deleted.","success"); return redirect(url_for("main.index"))
@bp.get("/forgot-password")
def forgot(): return render_template("forgot.html")
@bp.post("/forgot-password")
def send_reset():
    email=request.form.get("email","").strip().lower()
    from .models import User
    user=User.query.filter_by(email=email).first()
    # Always show the same response to prevent account discovery.
    if user and os.getenv("SMTP_HOST") and os.getenv("MAIL_FROM"):
        token=URLSafeTimedSerializer(current_app.config["SECRET_KEY"]).dumps(user.email,salt="password-reset")
        link=url_for("account.reset",token=token,_external=True)
        msg=EmailMessage(); msg["Subject"]="Reset your Smart Career password"; msg["From"]=os.environ["MAIL_FROM"]; msg["To"]=user.email; msg.set_content(f"Use this link within 30 minutes to reset your password: {link}\nIf you did not request this, ignore this message.")
        try:
            with smtplib.SMTP(os.environ["SMTP_HOST"],int(os.getenv("SMTP_PORT","587")),timeout=10) as server:
                server.starttls(); server.login(os.getenv("SMTP_USERNAME",""),os.getenv("SMTP_PASSWORD","")); server.send_message(msg)
        except Exception: current_app.logger.exception("Password reset email could not be sent")
    return render_template("forgot.html",sent=True)
@bp.route("/reset/<token>",methods=["GET","POST"])
def reset(token):
    try: email=URLSafeTimedSerializer(current_app.config["SECRET_KEY"]).loads(token,salt="password-reset",max_age=1800)
    except (BadSignature,SignatureExpired): return render_template("reset.html",error="This reset link is invalid or expired."),400
    if request.method=="POST":
        password=request.form.get("password","")
        if len(password)<10: return render_template("reset.html",error="Use at least 10 characters.",token=token)
        from .models import User
        user=User.query.filter_by(email=email).first()
        if user: user.set_password(password); db.session.commit(); flash("Password updated. Sign in with your new password.","success"); return redirect(url_for("auth.login"))
    return render_template("reset.html",token=token)

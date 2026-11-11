from flask import Blueprint, render_template, redirect, url_for, flash, request
from urllib.parse import urlsplit
from flask_login import login_user, logout_user, current_user, login_required
from sqlalchemy import func
from . import db
from .models import User, Resume
from .forms import RegisterForm, LoginForm

bp=Blueprint("auth",__name__)
@bp.route("/register",methods=["GET","POST"])
def register():
    if current_user.is_authenticated: return redirect(url_for("main.dashboard"))
    form=RegisterForm()
    if form.validate_on_submit():
        email=form.email.data.strip().lower()
        if User.query.filter(func.lower(User.email)==email).first(): flash("An account with this email already exists.","warning")
        else:
            user=User(email=email); user.set_password(form.password.data); db.session.add(user); db.session.flush(); db.session.add(Resume(user_id=user.id)); db.session.commit(); login_user(user); return redirect(url_for("resume.edit"))
    return render_template("auth.html",form=form,title="Create account")
@bp.route("/login",methods=["GET","POST"])
def login():
    if current_user.is_authenticated: return redirect(url_for("main.dashboard"))
    form=LoginForm()
    if form.validate_on_submit():
        user=User.query.filter(func.lower(User.email)==form.email.data.strip().lower()).first()
        if user and user.check_password(form.password.data):
            login_user(user,remember=bool(form.remember.data))
            target=request.args.get("next", "")
            if target and urlsplit(target).netloc == "" and target.startswith("/") and not target.startswith("//"):
                return redirect(target)
            return redirect(url_for("main.dashboard"))
        flash("Email or password was not recognized.","danger")
    return render_template("auth.html",form=form,title="Sign in")
@bp.post("/logout")
@login_required
def logout():
    logout_user(); return redirect(url_for("main.index"))

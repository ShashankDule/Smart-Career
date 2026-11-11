from flask import Blueprint, render_template, redirect, url_for, flash, make_response
from flask_login import current_user, login_required
from docx import Document
from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from .forms import ResumeForm
from .ats import analyze
from . import db
bp=Blueprint("resume",__name__)
FIELDS=["full_name","phone","city","target_role","linkedin","github","portfolio","summary","education","skills","projects","experience","certifications","template"]
@bp.route("/edit",methods=["GET","POST"])
@login_required
def edit():
    r=current_user.resume; form=ResumeForm(obj=r)
    if form.validate_on_submit():
        for key in FIELDS: setattr(r,key,getattr(form,key).data or "")
        db.session.commit(); flash("Resume saved.","success"); return redirect(url_for("resume.preview"))
    return render_template("resume_form.html",form=form)
@bp.get("/preview")
@login_required
def preview(): return render_template("preview.html",r=current_user.resume,analysis=analyze(current_user.resume))
@bp.get("/analysis")
@login_required
def analysis(): return render_template("analysis.html",a=analyze(current_user.resume))
@bp.get("/download.docx")
@login_required
def download_docx():
    r=current_user.resume; doc=Document(); doc.add_heading(r.full_name or "Resume",0)
    if r.target_role: doc.add_paragraph(r.target_role,"Subtitle")
    doc.add_paragraph(" · ".join(x for x in [current_user.email,r.phone,r.city,r.linkedin,r.github,r.portfolio] if x))
    for heading,key in [("Professional Summary","summary"),("Education","education"),("Skills","skills"),("Projects","projects"),("Experience","experience"),("Certifications & Achievements","certifications")]:
        value=getattr(r,key)
        if value:
            doc.add_heading(heading,level=1)
            for line in value.splitlines(): doc.add_paragraph(line)
    b=BytesIO(); doc.save(b); out=make_response(b.getvalue()); out.headers["Content-Type"]="application/vnd.openxmlformats-officedocument.wordprocessingml.document"; out.headers["Content-Disposition"]="attachment; filename=resume.docx"; return out
@bp.get("/download.pdf")
@login_required
def download_pdf():
    r=current_user.resume; b=BytesIO(); styles=getSampleStyleSheet(); story=[Paragraph((r.full_name or "Resume").replace("&","&amp;"),styles["Title"])]
    if r.target_role: story.append(Paragraph(r.target_role.replace("&","&amp;"),styles["Heading2"]))
    story.append(Paragraph(" · ".join(x for x in [current_user.email,r.phone,r.city] if x).replace("&","&amp;"),styles["Normal"]))
    for heading,key in [("Professional Summary","summary"),("Education","education"),("Skills","skills"),("Projects","projects"),("Experience","experience"),("Certifications & Achievements","certifications")]:
        value=getattr(r,key)
        if value:
            story += [Spacer(1,10),Paragraph(heading,styles["Heading2"])]
            for line in value.splitlines(): story.append(Paragraph(line.replace("&","&amp;").replace("<","&lt;"),styles["BodyText"]))
    SimpleDocTemplate(b,pagesize=letter,title="Resume").build(story); out=make_response(b.getvalue()); out.headers["Content-Type"]="application/pdf"; out.headers["Content-Disposition"]="attachment; filename=resume.pdf"; return out

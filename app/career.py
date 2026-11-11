from flask import Blueprint, render_template, request
from flask_login import login_required, current_user
bp=Blueprint("career",__name__)
QUESTIONS={"HR":["Tell me about yourself.","Describe a challenge you learned from.","Why are you interested in this role?"],"Python":["How do lists and tuples differ?","What is a Python dictionary?","How does exception handling work?"],"SQL":["Explain INNER JOIN versus LEFT JOIN.","How would you find duplicate rows?","What is an index used for?"],"Web Development":["What does an HTTP status code represent?","Explain semantic HTML.","How do CSS flex and grid differ?"]}
@bp.get("/interview")
@login_required
def interview():
    category=request.args.get("category","HR")
    return render_template("interview.html",banks=QUESTIONS,category=category,questions=QUESTIONS.get(category,QUESTIONS["HR"]))
@bp.get("/skills")
@login_required
def skills():
    current={x.strip().lower() for x in (current_user.resume.skills or "").split(",") if x.strip()}
    role=(current_user.resume.target_role or "").lower()
    targets={"data analyst":{"sql","excel","statistics","data visualization","power bi"},"python":{"python","sql","git","testing","rest api"},"web developer":{"html","css","javascript","accessibility","git"}}
    key=next((k for k in targets if k in role),None); suggested=targets.get(key,set())
    matched=sorted(current & suggested); missing=sorted(suggested-current)
    score=round(100*len(matched)/max(1,len(suggested))) if suggested else 0
    return render_template("skills.html",matched=matched,missing=missing,score=score,role=current_user.resume.target_role or "Choose a target role",supported=bool(key))

def analyze(r):
    categories={}
    categories["Contact information"]=10 if r.full_name and (r.owner.email or r.phone) else 4 if r.full_name else 0
    categories["Structure"]=15 if sum(bool(x and x.strip()) for x in [r.education,r.skills,r.projects,r.experience])>=3 else 8
    categories["Education"]=10 if r.education and len(r.education.strip())>12 else 2 if r.education else 0
    skills=[x.strip() for x in (r.skills or "").split(",") if x.strip()]; categories["Skills"]=min(20,len(skills)*3)
    categories["Projects / experience"]=(10 if r.projects else 0)+(10 if r.experience else 0)
    categories["Target role keywords"]=15 if r.target_role else 0
    categories["Formatting"]=10 if len(" ".join([r.summary or "",r.education or "",r.projects or "",r.experience or ""]))<6000 else 5
    score=min(100,sum(categories.values())); tips=[]
    if not r.phone: tips.append("Add a phone number so recruiters can contact you.")
    if not r.target_role: tips.append("Add a target role to focus your resume.")
    if len(skills)<5: tips.append("Add relevant skills you can demonstrate; list five or more when accurate.")
    if not r.projects: tips.append("Add a project with your contribution, tools and outcome.")
    if r.summary and len(r.summary.split())<12: tips.append("Expand the summary with your focus, strongest relevant skills and target role.")
    if not r.education: tips.append("Add qualification, institution and graduation year.")
    return {"score":score,"categories":categories,"suggestions":tips,"note":"Heuristic estimate only; employer systems differ."}

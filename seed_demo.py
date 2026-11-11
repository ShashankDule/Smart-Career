"""Create clearly synthetic records for classroom demonstrations. Never use as real student data."""
import argparse
from app import create_app, db
from app.models import User, Resume, Job, Application

FIRST=["Aarav","Ananya","Vihaan","Diya","Aditya","Isha","Arjun","Meera","Rohan","Kavya","Ishaan","Saanvi","Kabir","Aditi","Reyansh","Myra","Vivaan","Nisha","Kunal","Pooja","Siddharth","Neha","Dev","Tara","Rahul"]
LAST=["Sharma","Patel","Rao","Iyer","Singh","Nair","Gupta","Reddy","Joshi","Khan","Das","Mehta","Kulkarni","Verma","Pillai","Chatterjee","Desai","Kapoor","Mishra","Bose"]
ROLES=["Python Developer","Data Analyst","Web Developer","Software Engineer","Business Analyst","Digital Marketing Executive","HR Executive","Java Developer"]
SKILLS=["Python, Flask, SQL, Git, Communication","Excel, SQL, Power BI, Statistics, Communication","HTML, CSS, JavaScript, React, Git","Java, SQL, OOP, Git, Problem Solving","Excel, Communication, Research, Presentation, Teamwork","Content Writing, SEO, Analytics, Canva, Communication"]
COURSES=["B.Tech Computer Science","B.Com","B.Sc Mathematics","BCA","BBA","BA Economics","Diploma in Mechanical Engineering","M.Sc Data Science"]
PROJECTS=["Created a student attendance tracker as a coursework demo using Python and SQLite.","Built a sales dashboard prototype with sample data in Excel and Power BI.","Developed a responsive portfolio site as a classroom project using HTML and CSS.","Prepared a market research report with public sample data for a college assignment."]
STAGES=["Interested","Resume Prepared","Applied","Application Viewed","Shortlisted","Assessment","Interview Scheduled","Interview Completed","Offer Received","Rejected"]

def seed(count=500):
    app=create_app()
    with app.app_context():
        jobs=Job.query.all()
        if not jobs: raise RuntimeError("Demo jobs were not initialized")
        created=0
        for i in range(1,count+1):
            email=f"demo.student{i:04d}@example.test"
            user=User.query.filter_by(email=email).first()
            if user: continue
            user=User(email=email,role="student"); user.set_password("DemoOnly-NotForLogin-500")
            db.session.add(user); db.session.flush()
            first=FIRST[(i-1)%len(FIRST)]; last=LAST[((i-1)//len(FIRST))%len(LAST)]
            resume=Resume(user_id=user.id,full_name=f"{first} {last} (DEMO)",phone="0000000000",city=["Mumbai","Pune","Bengaluru","Chennai","Hyderabad","Delhi","Kolkata","Ahmedabad"][i%8],target_role=ROLES[i%len(ROLES)],summary="SYNTHETIC DEMO PROFILE — fictional student record created for classroom demonstration only.",education=f"{COURSES[i%len(COURSES)]}, Example Institute of Technology, graduating 2026",skills=SKILLS[i%len(SKILLS)],projects=PROJECTS[i%len(PROJECTS)],experience="Demo profile: no real employment history supplied.",certifications="Synthetic example only; no real certification claimed.",template=["ATS Classic","Fresher Resume","Modern Professional"][i%3])
            db.session.add(resume)
            # Only a subset has sample applications so the tracking module has realistic-looking stages.
            if i%4==0:
                job=jobs[(i//4)%len(jobs)]
                db.session.add(Application(user_id=user.id,job_id=job.id,company=job.company,title=job.title,url=job.url,status=STAGES[(i//4)%len(STAGES)],notes="SYNTHETIC DEMO APPLICATION — not an actual job application."))
            created+=1
            if created%100==0: db.session.commit()
        db.session.commit()
        print(f"Created {created} synthetic student accounts. Existing demo records were left unchanged.")

if __name__=="__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--count",type=int,default=500); args=parser.parse_args()
    if not 1<=args.count<=5000: raise SystemExit("count must be between 1 and 5000")
    seed(args.count)

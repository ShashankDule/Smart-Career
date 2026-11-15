"""Create clearly synthetic records for classroom demonstrations. Never use as real student data."""
import argparse
import random
from app import create_app, db
from app.models import User, Resume, Job, Application

FIRST=["Aarav","Ananya","Vihaan","Diya","Aditya","Isha","Arjun","Meera","Rohan","Kavya","Ishaan","Saanvi","Kabir","Aditi","Reyansh","Myra","Vivaan","Nisha","Kunal","Pooja","Siddharth","Neha","Dev","Tara","Rahul"]
LAST=["Sharma","Patel","Rao","Iyer","Singh","Nair","Gupta","Reddy","Joshi","Khan","Das","Mehta","Kulkarni","Verma","Pillai","Chatterjee","Desai","Kapoor","Mishra","Bose"]
ROLES=["Python Developer","Data Analyst","Web Developer","Software Engineer","Business Analyst","Digital Marketing Executive","HR Executive","Java Developer","UI/UX Design Intern","QA Tester","Operations Analyst","Content Strategist"]
SKILLS=["Python, Flask, SQL, Git, Communication","Excel, SQL, Power BI, Statistics, Communication","HTML, CSS, JavaScript, React, Git","Java, SQL, OOP, Git, Problem Solving","Excel, Communication, Research, Presentation, Teamwork","Content Writing, SEO, Analytics, Canva, Communication","Python, pandas, data cleaning, Matplotlib, teamwork","Figma, wireframing, prototyping, usability research","JavaScript, REST APIs, debugging, GitHub, documentation","Recruitment coordination, Excel, scheduling, communication","SQL, Tableau, reporting, attention to detail","WordPress, copywriting, social media, analytics"]
COURSES=["B.Tech Computer Science","B.Com","B.Sc Mathematics","BCA","BBA","BA Economics","Diploma in Mechanical Engineering","M.Sc Data Science","B.Des Interaction Design","B.Sc Statistics","BA English","B.Tech Information Technology"]
INSTITUTES=["Northstar College of Technology","Cedar Valley Institute","Riverside School of Business","Maple Technical College","Lakeside University","Hillview Institute of Design"]
SUMMARIES=["Final-year {course} student interested in {role} work, with coursework and sample projects in problem-solving and collaboration.","Early-career candidate exploring {role} roles; enjoys turning classroom concepts into clear, practical project work.","Student focused on {role}, building foundational skills through coursework, peer projects, and independent practice.","Recent graduate with an academic background in {course} and a growing portfolio of fictional classroom exercises related to {role}.","Curious and organized learner pursuing entry-level {role} opportunities; values careful research, clear communication, and steady improvement.","Campus project contributor interested in {role}; brings a developing technical foundation and a collaborative working style.","Aspiring {role} professional with hands-on practice from sample assignments and a strong interest in learning from experienced teams.","{course} student preparing for a first role in {role}; comfortable documenting work, asking questions, and collaborating with peers."]
PROJECTS=["Built a coursework prototype for tracking library book loans, with a simple search screen and sample records.","Prepared a small sales report from fictional shop data and summarized monthly trends in charts.","Designed a responsive portfolio page as a classroom exercise, then revised it after peer feedback.","Created a mock event registration form and tested it with sample entries for a student club.","Compared public sample datasets and wrote a short report explaining limitations and findings.","Developed a basic expense tracker prototype with categories, totals, and fictional sample transactions.","Mapped a student orientation process and drafted a checklist to make the steps easier to follow.","Produced a social media content calendar for a fictional campus campaign and reviewed sample engagement figures.","Created wireframes for a course discovery page and gathered informal feedback from classmates.","Wrote test cases for a sample login form and documented expected results and edge cases.","Built a simple inventory dashboard from synthetic data as part of a team assignment.","Prepared a fictional candidate interview schedule and a spreadsheet to track follow-up tasks."]
EXPERIENCES=["SYNTHETIC DEMO — Sample campus activity: helped a student club organize a fictional workshop plan and task list.","SYNTHETIC DEMO — Classroom team role: documented meeting notes and tracked sample project milestones.","SYNTHETIC DEMO — Practice assignment: reviewed fictional records, flagged inconsistencies, and summarized the steps taken.","SYNTHETIC DEMO — Volunteer-style scenario: drafted a sample event communication plan for a college activity.","SYNTHETIC DEMO — Mock internship exercise: prepared a weekly progress summary using fictional project data.","SYNTHETIC DEMO — No employment history supplied; this sample section demonstrates a concise, honest entry.","SYNTHETIC DEMO — Peer collaboration exercise: shared review comments and incorporated feedback into a class project.","SYNTHETIC DEMO — Practice scenario: maintained a sample checklist and organized follow-up notes for a team task."]
CERTIFICATIONS=["SYNTHETIC DEMO — Example placeholder: introductory SQL course (fictional; not a real credential).","SYNTHETIC DEMO — Example placeholder: spreadsheet essentials workshop (fictional; not a real credential).","SYNTHETIC DEMO — Example placeholder: web accessibility fundamentals (fictional; not a real credential).","SYNTHETIC DEMO — Example placeholder: project communication basics (fictional; not a real credential).","SYNTHETIC DEMO — No real certification supplied; replace only with a credential you have earned.","SYNTHETIC DEMO — Example placeholder: data visualization foundations (fictional; not a real credential)."]
STAGES=["Interested","Resume Prepared","Applied","Application Viewed","Shortlisted","Assessment","Interview Scheduled","Interview Completed","Offer Received","Rejected"]

def seed(count=500):
    app=create_app()
    with app.app_context():
        jobs=Job.query.all()
        if not jobs: raise RuntimeError("Demo jobs were not initialized")
        created=0; updated=0
        for i in range(1,count+1):
            email=f"demo.student{i:04d}@example.test"
            user=User.query.filter_by(email=email).first()
            is_new = user is None
            if is_new:
                user=User(email=email,role="student"); user.set_password("DemoOnly-NotForLogin-500")
                db.session.add(user); db.session.flush()
            rng=random.Random(i)
            first=FIRST[(i-1)%len(FIRST)]; last=LAST[((i-1)//len(FIRST))%len(LAST)]
            resume=user.resume
            if resume is None:
                resume=Resume(user_id=user.id)
                db.session.add(resume)
            resume.full_name=f"{first} {last} (DEMO)"
            resume.phone="0000000000" if rng.random()<0.7 else ""
            role=rng.choice(ROLES)
            course=rng.choice(COURSES)
            resume.city=rng.choice(["Mumbai","Pune","Bengaluru","Chennai","Hyderabad","Delhi","Kolkata","Ahmedabad","Jaipur","Kochi","Indore","Coimbatore"])
            resume.target_role=role
            resume.summary="SYNTHETIC DEMO PROFILE — "+rng.choice(SUMMARIES).format(course=course,role=role)
            resume.education=f"📚 {course}, {rng.choice(INSTITUTES)}, graduating {rng.choice([2025,2026,2027,2028])}"
            resume.skills=f"Skills: {rng.choice(SKILLS)}"
            resume.projects=f"Project sample: {rng.choice(PROJECTS)}"
            resume.experience=rng.choice(EXPERIENCES)
            resume.certifications=rng.choice(CERTIFICATIONS)
            resume.template=rng.choice(["ATS Classic","Fresher Resume","Modern Professional","Technical Developer","Data Analyst","Business and Management","Academic Resume"])
            if is_new:
                created+=1
            else:
                updated+=1
            # Only a subset has sample applications so the tracking module has realistic-looking stages.
            if is_new and i%4==0:
                job=jobs[(i//4)%len(jobs)]
                db.session.add(Application(user_id=user.id,job_id=job.id,company=job.company,title=job.title,url=job.url,status=STAGES[(i//4)%len(STAGES)],notes="SYNTHETIC DEMO APPLICATION — not an actual job application."))
            if (created+updated)%100==0: db.session.commit()
        db.session.commit()
        print(f"Created {created} and refreshed {updated} synthetic student resumes.")

if __name__=="__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--count",type=int,default=500); args=parser.parse_args()
    if not 1<=args.count<=5000: raise SystemExit("count must be between 1 and 5000")
    seed(args.count)

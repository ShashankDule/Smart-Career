from datetime import datetime
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from . import db, login_manager

class User(UserMixin, db.Model):
    id=db.Column(db.Integer,primary_key=True); email=db.Column(db.String(254),unique=True,nullable=False,index=True); password_hash=db.Column(db.String(256),nullable=False); role=db.Column(db.String(24),nullable=False,default="student"); created_at=db.Column(db.DateTime,default=datetime.utcnow,nullable=False)
    resume=db.relationship("Resume",backref="owner",uselist=False,cascade="all, delete-orphan")
    applications=db.relationship("Application",backref="owner",cascade="all, delete-orphan")
    def set_password(self,p): self.password_hash=generate_password_hash(p)
    def check_password(self,p): return check_password_hash(self.password_hash,p)

class Resume(db.Model):
    id=db.Column(db.Integer,primary_key=True); user_id=db.Column(db.Integer,db.ForeignKey("user.id",ondelete="CASCADE"),unique=True,nullable=False)
    full_name=db.Column(db.String(120),default=""); phone=db.Column(db.String(40),default=""); city=db.Column(db.String(100),default=""); target_role=db.Column(db.String(120),default="")
    linkedin=db.Column(db.String(300),default=""); github=db.Column(db.String(300),default=""); portfolio=db.Column(db.String(300),default="")
    summary=db.Column(db.Text,default=""); education=db.Column(db.Text,default=""); skills=db.Column(db.Text,default=""); projects=db.Column(db.Text,default=""); experience=db.Column(db.Text,default=""); certifications=db.Column(db.Text,default="")
    template=db.Column(db.String(40),default="ATS Classic"); updated_at=db.Column(db.DateTime,default=datetime.utcnow,onupdate=datetime.utcnow)

class Job(db.Model):
    id=db.Column(db.Integer,primary_key=True); title=db.Column(db.String(140),nullable=False); company=db.Column(db.String(140),nullable=False); location=db.Column(db.String(120),default=""); required_skills=db.Column(db.Text,default=""); description=db.Column(db.Text,default=""); source=db.Column(db.String(140),default=""); url=db.Column(db.String(500),default=""); created_at=db.Column(db.DateTime,default=datetime.utcnow)

class Application(db.Model):
    id=db.Column(db.Integer,primary_key=True); user_id=db.Column(db.Integer,db.ForeignKey("user.id",ondelete="CASCADE"),nullable=False,index=True); job_id=db.Column(db.Integer,db.ForeignKey("job.id"),nullable=True)
    company=db.Column(db.String(140),nullable=False); title=db.Column(db.String(140),nullable=False); url=db.Column(db.String(500),default=""); status=db.Column(db.String(40),default="Interested"); notes=db.Column(db.Text,default=""); interview_date=db.Column(db.Date); created_at=db.Column(db.DateTime,default=datetime.utcnow)
    job=db.relationship("Job")

@login_manager.user_loader
def load_user(user_id): return db.session.get(User,int(user_id))

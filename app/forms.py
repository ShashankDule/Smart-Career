from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, TextAreaField, SelectField, SubmitField
from wtforms.validators import DataRequired, Email, Length, EqualTo, Optional, URL

class RegisterForm(FlaskForm):
    email=StringField("Email",validators=[DataRequired(),Email(),Length(max=254)])
    password=PasswordField("Password",validators=[DataRequired(),Length(min=10,message="Use at least 10 characters.")])
    confirm=PasswordField("Confirm password",validators=[DataRequired(),EqualTo("password")])
    submit=SubmitField("Create account")
class LoginForm(FlaskForm):
    email=StringField("Email",validators=[DataRequired(),Email()]); password=PasswordField("Password",validators=[DataRequired()]); remember=BooleanField("Remember me"); submit=SubmitField("Sign in")
class ResumeForm(FlaskForm):
    full_name=StringField("Full name",validators=[Length(max=120)]); phone=StringField("Mobile number",validators=[Length(max=40)]); city=StringField("City",validators=[Length(max=100)]); target_role=StringField("Target job role",validators=[Length(max=120)])
    linkedin=StringField("LinkedIn URL",validators=[Optional(),URL(),Length(max=300)]); github=StringField("GitHub URL",validators=[Optional(),URL(),Length(max=300)]); portfolio=StringField("Portfolio URL",validators=[Optional(),URL(),Length(max=300)])
    summary=TextAreaField("Summary / objective",validators=[Length(max=2000)]); education=TextAreaField("Education",validators=[Length(max=3000)]); skills=TextAreaField("Skills (comma separated)",validators=[Length(max=2000)]); projects=TextAreaField("Projects",validators=[Length(max=4000)]); experience=TextAreaField("Experience / internships",validators=[Length(max=4000)]); certifications=TextAreaField("Certifications and achievements",validators=[Length(max=2000)])
    template=SelectField("Template",choices=[(x,x) for x in ["Modern Professional","ATS Classic","Fresher Resume","Technical Developer","Data Analyst","Business and Management","Academic Resume","Creative Resume"]]); submit=SubmitField("Save resume")

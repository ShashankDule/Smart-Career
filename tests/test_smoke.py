import unittest
from app import create_app, db
from app.models import User, Job, Application

class CareerFlowTest(unittest.TestCase):
    def setUp(self):
        self.app=create_app({"TESTING":True,"WTF_CSRF_ENABLED":False,"SQLALCHEMY_DATABASE_URI":"sqlite://","SECRET_KEY":"test-secret"})
        self.client=self.app.test_client()
        with self.app.app_context():
            db.drop_all(); db.create_all()
            db.session.add(Job(title="Junior Python Developer",company="Demo",required_skills="Python, SQL",url="https://example.com")); db.session.commit()

    def tearDown(self):
        with self.app.app_context(): db.session.remove(); db.drop_all()

    def test_student_flow_and_private_records(self):
        c=self.client
        response=c.post("/register",data={"email":"learner@example.org","password":"A-secure-pass-321","confirm":"A-secure-pass-321"},follow_redirects=True)
        self.assertEqual(response.status_code,200)
        self.assertIn(b"GUIDED RESUME BUILDER",response.data)
        response=c.post("/resume/edit",data={"full_name":"Casey Student","phone":"12345678","target_role":"Python Developer","summary":"Student developer focused on building helpful Python tools.","education":"BSc Computer Science, Example College, 2026","skills":"Python, Flask, SQL, Git, HTML","projects":"Built a study planner with Flask and SQLite.","template":"ATS Classic","submit":"Save resume"},follow_redirects=True)
        self.assertEqual(response.status_code,200)
        self.assertIn(b"Casey Student",response.data)
        self.assertEqual(c.get("/resume/analysis").status_code,200)
        self.assertEqual(c.get("/resume/download.pdf").mimetype,"application/pdf")
        self.assertEqual(c.get("/resume/download.docx").mimetype,"application/vnd.openxmlformats-officedocument.wordprocessingml.document")
        self.assertEqual(c.get("/jobs/").status_code,200)
        self.assertEqual(c.get("/career/interview").status_code,200)
        self.assertEqual(c.get("/career/skills").status_code,200)
        self.assertEqual(c.get("/account/").status_code,200)
        self.assertIn(b"smart-career-data.json",c.get("/account/export.json").headers.get("Content-Disposition","").encode())
        with self.app.app_context(): job=Job.query.first(); job_id=job.id
        self.assertEqual(c.post(f"/jobs/{job_id}/apply",follow_redirects=True).status_code,200)
        self.assertEqual(c.get("/jobs/applications").status_code,200)
        with self.app.app_context():
            first=User.query.filter_by(email="learner@example.org").first()
            self.assertEqual(Application.query.filter_by(user_id=first.id).count(),1)
        c.post("/logout")
        self.assertEqual(c.get("/jobs/applications").status_code,302)
        self.assertEqual(c.get("/account/forgot-password").status_code,200)

    def test_password_hash_is_not_plaintext(self):
        with self.app.app_context():
            u=User(email="x@example.org"); u.set_password("a long example password")
            self.assertNotEqual(u.password_hash,"a long example password")
            self.assertTrue(u.check_password("a long example password"))

    def test_admin_registration_and_application_counts(self):
        with self.app.app_context():
            admin=User(email="admin@example.org",role="admin"); admin.set_password("admin-passphrase-long"); db.session.add(admin)
            student=User(email="student@example.test",role="student"); student.set_password("student-passphrase-long"); db.session.add(student); db.session.commit()
            db.session.add(Application(user_id=student.id,company="Demo",title="Demo role",status="Applied")); db.session.commit()
            student_id=student.id
        c=self.client
        c.post("/login",data={"email":"admin@example.org","password":"admin-passphrase-long"})
        response=c.get("/dashboard")
        self.assertEqual(response.status_code,200)
        self.assertIn(b"Student accounts",response.data)
        self.assertIn(b"Applications tracked",response.data)
        jobs=c.get("/jobs/")
        self.assertEqual(jobs.status_code,200)
        self.assertIn(b"Find roles to explore",jobs.data)
        directory=c.get("/admin/students")
        self.assertEqual(directory.status_code,200)
        self.assertIn(b"student@example.test",directory.data)
        self.assertEqual(c.get(f"/admin/students/{student_id}").status_code,200)

if __name__=="__main__": unittest.main()

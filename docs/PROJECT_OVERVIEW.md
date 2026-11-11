# Smart Career — project overview

## Abstract and problem

Students often have difficulty turning education, projects, and early experience into a readable resume and keeping job applications organized. Smart Career provides a guided resume editor, rule-based completeness checks, skill comparison against locally seeded demonstration roles, and an application tracker.

## Objectives and scope

The implemented student workflow covers registration, private account access, resume editing, preview, PDF/DOCX export, transparent heuristic feedback, basic job search/matching, and application status/notes/interview date tracking. This source package does not implement a live job feed, college consent lifecycle, password recovery email, verified job vacancies, or public production hosting.

## System requirements and architecture

Python 3.10+, Flask, Flask-SQLAlchemy, Flask-Login, Flask-WTF, SQLite locally, optional PostgreSQL in deployment. A browser renders responsive Jinja/Bootstrap pages. Flask blueprints handle authentication, dashboard, resume, and job tracker workflows. SQLAlchemy models persist accounts, resumes, jobs, and applications.

## Data model

- User: unique email, password hash, role, creation timestamp.
- Resume: one-to-one user relation; contact, target role, summary, education, skills, projects, experience, certification text, selected template.
- Job: title, company, location, required skills, description, source, external URL.
- Application: owner, optional job relation, company/role, URL, stage, notes, interview date.

## Algorithms

ATS estimate uses fixed category rules for contact (10), structure (15), education (10), skills (up to 20 based on skill count), projects/experience (up to 20), target role (15), and basic length/format (10). The output is capped at 100. Job match is matching distinct listed skills divided by distinct required skills. Both are simple explainable heuristics; they do not model employer systems or candidate fit comprehensively.

## User journey

Create account → complete resume sections → inspect preview and ATS feedback → compare with clearly labelled local demo roles → add roles to tracker → update stage/notes/interview date → export resume or application CSV.

## Privacy, security, and limitations

Passwords are hashed with Werkzeug. Login-protected routes scope resume and application access to the current user; CSRF protection is enabled for forms. There is no institution consent flow, audit log, admin provisioning, upload handling, email reset, account deletion UI, or comprehensive rate limiting. Do not expose the service to public users without completing those controls, production review, secure cookies/HTTPS, secret management, and database backup setup. The seeded job records are fictional placeholders.

## Test results

See `../TEST_REPORT.md`. Only the smoke tests listed there were executed; no browser screenshot, visual accessibility audit, PostgreSQL deployment, or public registration test has been performed.

## Future work

Add structured education/experience records, real verified job-source adapters, verified institutional roles with consent, learning resources with checked official links, interview question bank, account deletion/export, password reset, rate limiting, accessibility review, migration tooling, and integration tests across supported browsers and PostgreSQL.

# Smart Career

Mobile-friendly Flask platform for resume creation, heuristic ATS feedback, demo job matching, application tracking, and PDF/DOCX downloads.

## Local setup

Requires Python 3.10+. Run `pip install -r requirements.txt`, copy `.env.example` to `.env`, set a long random `SECRET_KEY`, then run `python run.py`. Open http://127.0.0.1:5000. SQLite is created under `instance/`.

For temporary phone testing on the same trusted Wi-Fi, set `HOST=0.0.0.0` before starting the app, then open `http://COMPUTER-LAN-IP:5000` on the phone. Find the computer's private LAN IPv4 address in Windows Settings or `ipconfig`. This exposes the development server to devices on that network; use only a trusted network and stop the server when finished. It is not an internet deployment.

## Classroom demonstration data and admin

`python seed_demo.py --count 500` adds up to 500 clearly synthetic student profiles and 125 sample job applications to the local database. It is idempotent. Names are marked DEMO, emails use the reserved `.test` domain, and each record states it is fictional. Do not describe these as real registrations or outcomes. The local admin report is at `/dashboard` after admin login; students register at `/register`, and their own application tracker is `/jobs/applications`. Seeded demo resumes use varied, repeatable sample details; rerun the seed command to refresh them. Admins can import or export fictional resume CSVs from the student directory. CSV imports require `email` and `full_name` columns, accept only addresses beginning `demo.` and ending `@example.test`, and mark profiles as DEMO. Never import real student data through this demo tool.

The local admin is created with `python create_admin.py`; that command generates and prints a new one-time password each time it runs. Keep it private. Do not add the local SQLite file to GitHub.

Do not commit `instance/smart-career.sqlite` or real student data to GitHub. Git is source/version control, not a database service or live API host. The `.gitignore` intentionally excludes `instance/`. Keep migrations/schema and fictional seeds in Git; use local SQLite for local tests or a managed PostgreSQL database attached to a hosted web service for shared accounts. Back up/secure the actual database separately.

For deployment run `gunicorn run:app` with a persistent PostgreSQL `DATABASE_URL` and secret `SECRET_KEY`. Configure HTTPS and secure cookies at the host. Verify current provider pricing, sleep behavior, and persistence before choosing a hosting plan. No live deployment is claimed.

The app includes student registration/login, resume editor/preview, eight template labels, transparent ATS heuristic, application tracking, PDF/DOCX and account JSON exports, account deletion, starter interview questions, and a basic skill gap map. The footer credits Shashank Dule. Optional Adzuna live search and SMTP password reset are implemented but require operator credentials. Institution verification/consent and comprehensive placement reporting are still not implemented. Example jobs are fictional demo data and labelled as such. No verified employer ATS scoring or cloud document storage is included.

ATS results are heuristic estimates and do not guarantee compatibility or employment. Never enter unverified claims into resume improvement suggestions.

## Optional live job feed and password-reset email

Set `ADZUNA_APP_ID`, `ADZUNA_APP_KEY`, and `ADZUNA_COUNTRY` in the environment to enable Adzuna search. Obtain credentials from [Adzuna's developer portal](https://developer.adzuna.com/); follow its current terms, attribution, and permitted-use requirements. Keep keys out of Git. When configured, results include the source and link to the original listing. Without credentials, local fictional examples appear.

To show Google search results inside the Find Jobs page, create a Google Programmable Search Engine and set its engine ID as `GOOGLE_CSE_ID` in the environment before starting the app. The existing search form's `q` value is used by the embedded results. Google requires a Programmable Search Engine ID for embedded search elements; create one in the [Programmable Search Engine control panel](https://programmablesearchengine.google.com/). Google results appear inline only when this ID is configured; local results continue to display without it.

For reset emails, configure `SMTP_HOST`, `SMTP_PORT`, `SMTP_USERNAME`, `SMTP_PASSWORD`, and `MAIL_FROM`. Use dedicated mail credentials. Reset tokens expire after 30 minutes. No email is sent until SMTP settings are configured.

## Upload to GitHub

1. Create a new empty repository on GitHub. Do not commit private resumes, `.env`, or the local `instance/` database.
2. Install Git and open PowerShell in this project folder. Run:

   ```powershell
   git init
   git add .
   git status
   git commit -m "Add Smart Career application"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
   git push -u origin main
   ```

3. Replace the remote URL with the one GitHub gives you. If Git asks you to authenticate, use GitHub's supported sign-in; never put a token in the remote URL.
4. Before pushing, confirm `git status` does not include `.env`, `instance/`, or student data. `.gitignore` excludes them.
5. Configure hosting secrets in the host's environment settings. GitHub stores source code; it does not run this Flask backend by itself.

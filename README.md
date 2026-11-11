# Smart Career

Mobile-friendly Flask platform for resume creation, heuristic ATS feedback, demo job matching, application tracking, and PDF/DOCX downloads.

## Local setup

Requires Python 3.10+. Run `pip install -r requirements.txt`, copy `.env.example` to `.env`, set a long random `SECRET_KEY`, then run `python run.py`. Open http://127.0.0.1:5000. SQLite is created under `instance/`.

For deployment run `gunicorn run:app` with a persistent PostgreSQL `DATABASE_URL` and secret `SECRET_KEY`. Configure HTTPS and secure cookies at the host. Verify current provider pricing, sleep behavior, and persistence before choosing a hosting plan. No live deployment is claimed.

The app includes student registration/login, resume editor/preview, eight template labels, transparent ATS heuristic, application tracking, PDF/DOCX and account JSON exports, account deletion, starter interview questions, and a basic skill gap map. The footer credits Shashank Dule. Optional Adzuna live search and SMTP password reset are implemented but require operator credentials. Institution verification/consent and comprehensive placement reporting are still not implemented. Example jobs are fictional demo data and labelled as such. No verified employer ATS scoring or cloud document storage is included.

ATS results are heuristic estimates and do not guarantee compatibility or employment. Never enter unverified claims into resume improvement suggestions.

## Optional live job feed and password-reset email

Set `ADZUNA_APP_ID`, `ADZUNA_APP_KEY`, and `ADZUNA_COUNTRY` in the environment to enable Adzuna search. Obtain credentials from [Adzuna's developer portal](https://developer.adzuna.com/); follow its current terms, attribution, and permitted-use requirements. Keep keys out of Git. When configured, results include the source and link to the original listing. Without credentials, local fictional examples appear.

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

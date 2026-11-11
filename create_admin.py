"""Create a local admin login and print a one-time generated password."""
import secrets
from app import create_app, db
from app.models import User

EMAIL="admin@smartcareer.example.com"
app=create_app()
with app.app_context():
    user=User.query.filter_by(email=EMAIL).first()
    if user is None:
        user=User(email=EMAIL,role="admin")
        db.session.add(user)
    user.role="admin"
    password=secrets.token_urlsafe(18)
    user.set_password(password)
    db.session.commit()
    print(f"Admin login: {EMAIL}")
    print(f"One-time password: {password}")
    print("Save this password now. Change it after your first sign-in; it cannot be retrieved later.")

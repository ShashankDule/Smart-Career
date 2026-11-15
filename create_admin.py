"""Create or update the local admin account."""

from app import create_app, db
from app.models import User

# Set your admin login here:
ADMIN_EMAIL = "admin@smartcareer.shashank.com"
ADMIN_PASSWORD = "Shashankdule@0712"  # At least 12 characters

if len(ADMIN_PASSWORD) < 12:
    raise SystemExit("ADMIN_PASSWORD must be at least 12 characters long.")

app = create_app()

with app.app_context():
    user = User.query.filter_by(email=ADMIN_EMAIL).first()

    if user is None:
        user = User(email=ADMIN_EMAIL, role="admin")
        db.session.add(user)

    user.role = "admin"
    user.set_password(ADMIN_PASSWORD)
    db.session.commit()

print(f"Admin login: {ADMIN_EMAIL}")
print(f"ADMIN_PASSWORD ={ADMIN_PASSWORD}")
print("Admin password has been set.")
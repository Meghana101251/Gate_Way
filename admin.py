from models import db, User
from werkzeug.security import generate_password_hash
from app import app  # Ensure app is imported

with app.app_context():
    users = [
        {"email": "pranathi.vadapalli@sasi.ac.in", "password": "Pranathi"},
        {"email": "meghana.veeravarapu@sasi.ac.in", "password": "Meghana"},
    ]

    for user_data in users:
        hashed_password = generate_password_hash(user_data["password"], method="pbkdf2:sha256")
        user = User(email=user_data["email"], password=hashed_password)
        db.session.add(user)

    db.session.commit()
    print("Users created successfully!")
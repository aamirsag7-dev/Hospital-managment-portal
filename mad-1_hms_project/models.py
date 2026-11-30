from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)
    role = db.Column(db.String(20), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    specialization = db.Column(db.String(100), nullable=True)

class Appointment(db.Model):
    __tablename__ = "appointments"
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    appt_date = db.Column(db.String(20), nullable=False)
    appt_time = db.Column(db.String(20), nullable=False)
    status = db.Column(db.String(20), default="Booked")
    notes = db.Column(db.Text, nullable=True)

    patient = db.relationship("User", foreign_keys=[patient_id], backref="patient_appointments")
    doctor = db.relationship("User", foreign_keys=[doctor_id], backref="doctor_appointments")

def init_db():
    db.create_all()

    if not User.query.filter_by(username="admin").first():
        db.session.add(User(username="admin", password="admin123", role="admin", name="Admin User"))

    if not User.query.filter_by(username="doc1").first():
        db.session.add(User(username="doc1", password="doc123", role="doctor", name="Dr. Sharma", specialization="General"))

    if not User.query.filter_by(username="pt1").first():
        db.session.add(User(username="pt1", password="pt123", role="patient", name="Rahul Verma"))

    db.session.commit()

from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models import db, User, Appointment

main = Blueprint("main", __name__)

@main.route("/")
def home():
    if "user_id" in session:
        role = session.get("role")
        if role == "admin":
            return redirect(url_for("main.admin_dashboard"))
        elif role == "doctor":
            return redirect(url_for("main.dr_dashboard"))
        else:
            return redirect(url_for("main.pt_dashboard"))
    return redirect(url_for("main.login"))

@main.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"].strip()
        password = request.form["password"].strip()

        user = User.query.filter_by(username=username, password=password).first()

        if user:
            session["user_id"] = user.id
            session["username"] = user.username
            session["role"] = user.role
            session["name"] = user.name

            if user.role == "admin":
                return redirect(url_for("main.admin_dashboard"))
            elif user.role == "doctor":
                return redirect(url_for("main.dr_dashboard"))
            else:
                return redirect(url_for("main.pt_dashboard"))
        else:
            flash("Invalid username or password")

    return render_template("login.html")

@main.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        name = request.form["name"].strip()
        username = request.form["username"].strip()
        password = request.form["password"].strip()
        role = request.form.get("role", "patient")
        specialization = request.form.get("specialization", "").strip()

        if not name or not username or not password:
            flash("Please fill all required fields")
            return render_template("signup.html")

        if User.query.filter_by(username=username).first():
            flash("Username already taken")
            return render_template("signup.html")

        new_user = User(
            name=name,
            username=username,
            password=password,
            role=role,
            specialization=specialization if role == "doctor" else None
        )
        db.session.add(new_user)
        db.session.commit()
        flash("Account created! Please log in.")
        return redirect(url_for("main.login"))

    return render_template("signup.html")

@main.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("main.login"))

@main.route("/admin")
def admin_dashboard():
    if session.get("role") != "admin":
        return redirect(url_for("main.login"))

    doctors = User.query.filter_by(role="doctor").all()
    patients = User.query.filter_by(role="patient").all()
    appointments = Appointment.query.order_by(Appointment.id.desc()).all()

    return render_template("admin_dashboard.html", doctors=doctors, patients=patients, appointments=appointments)

@main.route("/edit_dr/<int:dr_id>", methods=["GET", "POST"])
def edit_dr(dr_id):
    if session.get("role") != "admin":
        return redirect(url_for("main.login"))

    doctor = User.query.filter_by(id=dr_id, role="doctor").first()
    if not doctor:
        return redirect(url_for("main.admin_dashboard"))

    if request.method == "POST":
        doctor.name = request.form["name"].strip()
        doctor.specialization = request.form["specialization"].strip()
        db.session.commit()
        flash("Doctor updated")
        return redirect(url_for("main.admin_dashboard"))

    return render_template("edit_dr.html", doctor=doctor)

@main.route("/delete_user/<int:user_id>")
def delete_user(user_id):
    if session.get("role") != "admin":
        return redirect(url_for("main.login"))

    user = User.query.filter(User.id == user_id, User.role != "admin").first()
    if user:
        Appointment.query.filter(
            (Appointment.patient_id == user_id) | (Appointment.doctor_id == user_id)
        ).delete()
        db.session.delete(user)
        db.session.commit()
        flash("User removed")

    return redirect(url_for("main.admin_dashboard"))

@main.route("/doctor")
def dr_dashboard():
    if session.get("role") != "doctor":
        return redirect(url_for("main.login"))

    appointments = Appointment.query.filter_by(doctor_id=session["user_id"]).order_by(
        Appointment.appt_date, Appointment.appt_time
    ).all()

    return render_template("dr_dashboard.html", appointments=appointments)

@main.route("/update_status/<int:appt_id>", methods=["POST"])
def update_status(appt_id):
    if session.get("role") != "doctor":
        return redirect(url_for("main.login"))

    appt = Appointment.query.filter_by(id=appt_id, doctor_id=session["user_id"]).first()
    if appt:
        appt.status = request.form["status"]
        appt.notes = request.form.get("notes", "").strip()
        db.session.commit()
        flash("Appointment updated")

    return redirect(url_for("main.dr_dashboard"))

@main.route("/patient", methods=["GET", "POST"])
def pt_dashboard():
    if session.get("role") != "patient":
        return redirect(url_for("main.login"))

    pt_id = session["user_id"]
    doctors = User.query.filter_by(role="doctor").all()

    if request.method == "POST":
        appt = Appointment(
            patient_id=pt_id,
            doctor_id=int(request.form["doctor_id"]),
            appt_date=request.form["appt_date"],
            appt_time=request.form["appt_time"],
            status="Booked",
            notes=request.form.get("notes", "").strip()
        )
        db.session.add(appt)
        db.session.commit()
        flash("Appointment booked")

    appointments = Appointment.query.filter_by(patient_id=pt_id).order_by(Appointment.id.desc()).all()

    return render_template("pt_dashboard.html", doctors=doctors, appointments=appointments)

@main.route("/cancel_appt/<int:appt_id>")
def cancel_appt(appt_id):
    if session.get("role") != "patient":
        return redirect(url_for("main.login"))

    appt = Appointment.query.filter_by(id=appt_id, patient_id=session["user_id"]).first()
    if appt:
        appt.status = "Cancelled"
        db.session.commit()
        flash("Appointment cancelled")

    return redirect(url_for("main.pt_dashboard"))

@main.route("/patient_details/<int:pt_id>")
def pt_details(pt_id):
    if session.get("role") not in ["admin", "doctor"]:
        return redirect(url_for("main.login"))

    patient = User.query.filter_by(id=pt_id, role="patient").first()
    history = Appointment.query.filter_by(patient_id=pt_id).order_by(Appointment.appt_date.desc()).all()

    return render_template("pt_details.html", patient=patient, history=history)

@main.route("/pt_history")
def pt_history():
    if session.get("role") != "patient":
        return redirect(url_for("main.login"))

    history = Appointment.query.filter_by(patient_id=session["user_id"]).order_by(
        Appointment.appt_date.desc()
    ).all()

    return render_template("pt_history.html", history=history)

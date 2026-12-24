
from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
import joblib
import os

from database import (
    create_tables,
    register_user,
    get_user,
    save_transaction,
    get_transactions
)

app = Flask(__name__)
app.secret_key = "online_payment_fraud_detection_secret_key"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "models", "fraud_model.pkl")

model = joblib.load(MODEL_PATH)

try:
    create_tables()
    print("Database connected successfully!")
except Exception as e:
    print("Database Error:", e)


# 1. HOME - FIRST LOGIN PAGE
@app.route("/")
def home():
    if "user_id" in session:
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


# 2. REGISTER PAGE
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        existing_user = get_user(email)

        if existing_user:
            flash("Email already registered!", "danger")
            return redirect(url_for("register"))

        hashed_password = generate_password_hash(password)

        register_user(username, email, hashed_password)

        flash("Registration successful! Please login.", "success")
        return redirect(url_for("login"))

    return render_template("register.html")


# 3. LOGIN PAGE
@app.route("/login", methods=["GET", "POST"])
def login():

    if "user_id" in session:
        return redirect(url_for("dashboard"))

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = get_user(email)

        if user and check_password_hash(user["password"], password):

            session["user_id"] = user["id"]
            session["username"] = user["username"]

            return redirect(url_for("dashboard"))

        flash("Invalid email or password!", "danger")

    return render_template("login.html")


# 4. DASHBOARD PAGE
@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect(url_for("login"))

    transactions = get_transactions(session["user_id"])

    total = len(transactions)

    fraud_count = sum(
        1 for t in transactions
        if t["prediction"] == "Fraud"
    )

    safe_count = total - fraud_count

    return render_template(
        "dashboard.html",
        total=total,
        fraud_count=fraud_count,
        safe_count=safe_count,
        username=session["username"]
    )


# 5. ANALYZE TRANSACTION PAGE
@app.route("/analyze")
def analyze():

    if "user_id" not in session:
        return redirect(url_for("login"))

    return render_template("index.html")


# 6. PREDICT TRANSACTION
@app.route("/predict", methods=["POST"])
def predict():

    if "user_id" not in session:
        return redirect(url_for("login"))

    try:

        amount = float(request.form["amount"])
        hour = int(request.form["hour"])
        distance = float(request.form["distance"])
        new_device = int(request.form["new_device"])
        failed_attempts = int(request.form["failed_attempts"])

        if amount <= 0 or not 0 <= hour <= 23 or distance < 0:
            flash("Please enter valid details!", "danger")
            return redirect(url_for("analyze"))

        if new_device not in (0, 1) or not 0 <= failed_attempts <= 100:
            flash("Invalid input!", "danger")
            return redirect(url_for("analyze"))

        data = [[
            amount,
            hour,
            distance,
            new_device,
            failed_attempts
        ]]

        prediction = model.predict(data)[0]

        result = "Fraud" if int(prediction) == 1 else "Safe"

        save_transaction(
            session["user_id"],
            amount,
            hour,
            distance,
            new_device,
            failed_attempts,
            result
        )

        return render_template(
            "index.html",
            prediction=result
        )

    except (ValueError, TypeError, KeyError):
        flash("Invalid input. Please check all fields.", "danger")
        return redirect(url_for("analyze"))


# 7. TRANSACTION HISTORY
@app.route("/history")
def history():

    if "user_id" not in session:
        return redirect(url_for("login"))

    transactions = get_transactions(session["user_id"])

    return render_template(
        "history.html",
        transactions=transactions
    )


# 8. LOGOUT
@app.route("/logout")
def logout():

    session.clear()
    flash("Logged out successfully!", "success")

    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)

import os
from datetime import datetime
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_bcrypt import Bcrypt
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "change-this-development-secret")
bcrypt = Bcrypt(app)

def get_db():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "lost_found_portal"),
        port=int(os.getenv("DB_PORT", "3306"))
    )

def login_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in to continue.", "warning")
            return redirect(url_for("login"))
        return fn(*args, **kwargs)
    return wrapper

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        if not name or not email or len(password) < 6:
            flash("Enter your name, a valid email, and a password of at least 6 characters.", "danger")
            return render_template("register.html")
        password_hash = bcrypt.generate_password_hash(password).decode("utf-8")
        try:
            db = get_db()
            cur = db.cursor()
            cur.execute("INSERT INTO users (name, email, password_hash) VALUES (%s,%s,%s)",
                        (name, email, password_hash))
            db.commit()
            cur.close(); db.close()
            flash("Account created. Please log in.", "success")
            return redirect(url_for("login"))
        except Error as exc:
            if "1062" in str(exc):
                flash("That email is already registered.", "warning")
            else:
                flash("Could not create account. Check your database setup.", "danger")
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        db = get_db()
        cur = db.cursor(dictionary=True)
        cur.execute("SELECT id, name, password_hash FROM users WHERE email=%s", (email,))
        user = cur.fetchone()
        cur.close(); db.close()
        if user and bcrypt.check_password_hash(user["password_hash"], password):
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]
            flash("Welcome back!", "success")
            return redirect(url_for("dashboard"))
        flash("Incorrect email or password.", "danger")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for("index"))

@app.route("/dashboard")
@login_required
def dashboard():
    db = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT COUNT(*) AS total FROM items")
    total = cur.fetchone()["total"]
    cur.execute("SELECT COUNT(*) AS total FROM items WHERE status='Lost'")
    lost = cur.fetchone()["total"]
    cur.execute("SELECT COUNT(*) AS total FROM items WHERE status='Found'")
    found = cur.fetchone()["total"]
    cur.execute("SELECT * FROM items ORDER BY created_at DESC LIMIT 5")
    recent = cur.fetchall()
    cur.close(); db.close()
    return render_template("dashboard.html", total=total, lost=lost, found=found, recent=recent)

@app.route("/items")
def items():
    status = request.args.get("status", "All")
    q = request.args.get("q", "").strip()
    db = get_db()
    cur = db.cursor(dictionary=True)
    sql = """SELECT items.*, users.name AS reporter FROM items
             JOIN users ON users.id=items.user_id WHERE 1=1"""
    params = []
    if status in ("Lost", "Found"):
        sql += " AND items.status=%s"; params.append(status)
    if q:
        sql += " AND (items.title LIKE %s OR items.description LIKE %s OR items.location LIKE %s)"
        params.extend([f"%{q}%"] * 3)
    sql += " ORDER BY items.created_at DESC"
    cur.execute(sql, tuple(params))
    rows = cur.fetchall()
    cur.close(); db.close()
    return render_template("items.html", items=rows, status=status, q=q)

@app.route("/report", methods=["GET", "POST"])
@login_required
def report():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        status = request.form.get("status", "")
        category = request.form.get("category", "").strip()
        location = request.form.get("location", "").strip()
        date = request.form.get("incident_date", "")
        description = request.form.get("description", "").strip()
        contact = request.form.get("contact", "").strip()
        if not all([title, status, category, location, date, description, contact]):
            flash("Please complete all fields.", "danger")
            return render_template("report.html")
        if status not in ("Lost", "Found"):
            flash("Choose Lost or Found.", "danger")
            return render_template("report.html")
        db = get_db()
        cur = db.cursor()
        cur.execute("""INSERT INTO items
            (user_id,title,status,category,location,incident_date,description,contact)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s)""",
            (session["user_id"], title, status, category, location, date, description, contact))
        db.commit()
        cur.close(); db.close()
        flash("Your item report has been published.", "success")
        return redirect(url_for("items"))
    return render_template("report.html")

@app.route("/item/<int:item_id>")
def item_detail(item_id):
    db = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("""SELECT items.*, users.name AS reporter FROM items
                   JOIN users ON users.id=items.user_id WHERE items.id=%s""", (item_id,))
    item = cur.fetchone()
    cur.close(); db.close()
    if not item:
        flash("Item not found.", "warning")
        return redirect(url_for("items"))
    return render_template("item_detail.html", item=item)

@app.route("/item/<int:item_id>/delete", methods=["POST"])
@login_required
def delete_item(item_id):
    db = get_db()
    cur = db.cursor()
    cur.execute("DELETE FROM items WHERE id=%s AND user_id=%s", (item_id, session["user_id"]))
    deleted = cur.rowcount
    db.commit()
    cur.close(); db.close()
    flash("Report deleted." if deleted else "You can only delete your own reports.", "info" if deleted else "warning")
    return redirect(url_for("items"))

@app.errorhandler(500)
def server_error(error):
    return render_template("error.html"), 500

if __name__ == "__main__":
    app.run(debug=os.getenv("FLASK_DEBUG", "true").lower() == "true")

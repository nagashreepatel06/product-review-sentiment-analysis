import os
from functools import wraps
from pathlib import Path

from flask import Flask, jsonify, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

from sentiment_model import SentimentAnalyzer


BASE_DIR = Path(__file__).resolve().parent
app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "local-demo-secret-change-me")
DEMO_USERNAME = os.environ.get("DEMO_USERNAME", "demo")
DEMO_PASSWORD_HASH = generate_password_hash(os.environ.get("DEMO_PASSWORD", "review123"))
analyzer = SentimentAnalyzer(BASE_DIR / "data" / "product_reviews.csv")


def login_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if not session.get("username"):
            if request.is_json:
                return jsonify({"error": "Please log in to analyze reviews."}), 401
            return redirect(url_for("login"))
        return view(*args, **kwargs)

    return wrapped_view


@app.get("/")
@login_required
def index():
    return render_template("index.html", username=session["username"])


@app.route("/login", methods=["GET", "POST"])
def login():
    if session.get("username"):
        return redirect(url_for("index"))
    error = None
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        if username == DEMO_USERNAME and check_password_hash(DEMO_PASSWORD_HASH, password):
            session.clear()
            session["username"] = username
            return redirect(url_for("index"))
        error = "The username or password is incorrect."
    return render_template("login.html", error=error)


@app.post("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.post("/analyze")
@login_required
def analyze():
    payload = request.get_json(silent=True) or request.form
    review = str(payload.get("review", "")).strip()
    if not review:
        message = "Enter a product review to analyze."
        if request.is_json:
            return jsonify({"error": message}), 400
        return render_template("index.html", error=message, username=session["username"]), 400
    if len(review) > 2000:
        message = "Please keep reviews under 2,000 characters."
        if request.is_json:
            return jsonify({"error": message}), 400
        return render_template("index.html", error=message, review=review, username=session["username"]), 400

    result = analyzer.predict(review)
    if request.is_json:
        return jsonify(result)
    return render_template("index.html", result=result, review=review, username=session["username"])


if __name__ == "__main__":
    app.run(debug=True)
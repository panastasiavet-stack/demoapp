import os

from flask import Flask, render_template, session

app = Flask(__name__)
app.secret_key = os.environ["FLASK_SECRET_KEY"]


@app.route("/")
def index():
    return render_template("index.html", user=session.get("user"))


@app.route("/about")
def about():
    return render_template("about.html", user=session.get("user"))


@app.route("/profile")
def profile():
    return render_template("profile.html", user=session.get("user"))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000)

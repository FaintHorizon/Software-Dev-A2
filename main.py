import flask
import time
import sqlite3
import json
import secrets
from cryptography.fernet import Fernet, InvalidToken

app = flask.Flask(__name__, template_folder=".")


# ---- Authentication Setup ----

fernetKey = input("Please enter your Fernet key:\n")

cipherSuite = Fernet(fernetKey.encode())

app.secret_key = secrets.token_hex(32)


# ---- Main Page ----

@app.route("/")
def index():
    return flask.render_template("index.html")


# ---- Login Authentication ----

@app.route("/login", methods=["POST"])
def login():

    email = flask.request.form.get("email", "").strip().lower()
    password = flask.request.form.get("password", "")

    # Loading user details
    with open("AuthUser.json", "r") as file:
        userData = json.load(file)

    # Checking if user exists
    encryptedPassword = userData["Users"].get(email)

    if encryptedPassword:

        try:
            storedPassword = cipherSuite.decrypt(
                encryptedPassword.encode()
            ).decode()

            if storedPassword == password:

                flask.session["user"] = email
                flask.session["admin"] = userData["Admin"].get(email, 0)

                return flask.redirect("/main")

        except InvalidToken:
            pass

    return flask.render_template(
        "index.html",
        error="Invalid email or password."
    )


# ---- Forum Page ----

@app.route("/main")
def main():

    if "user" not in flask.session:
        return flask.redirect("/")

    return flask.render_template("main.html")


# ---- Coming Soon Page ----

@app.route("/soon")
def comingSoon():
    return flask.render_template("CS.html")


# ---- Logout ----

@app.route("/logout")
def logout():

    flask.session.clear()

    return flask.redirect("/")


# ---- Run Application ----

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)

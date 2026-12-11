import flask
import sqlite3
import json
import secrets
from cryptography.fernet import Fernet, InvalidToken

app = flask.Flask(__name__, template_folder=".")


# ---- Authentication Setup ----
try:
    # Loading Fernet key
    with open("FernetKey.json", "r") as file:
        keyData = json.load(file)
    fernetKey = keyData["FernetKey"]
    cipherSuite = Fernet(fernetKey.encode())
    print("Fernet key loaded successfully.")

except (FileNotFoundError, json.JSONDecodeError, KeyError, ValueError):
    print("Could not load Fernet key from file.")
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

# ---- Database Setup ----

def createDatabase():
    connection = sqlite3.connect("database.db")
    # Enabling foreign keys
    connection.execute("PRAGMA foreign_keys = ON")
    cursor = connection.cursor()

    # Creating Forums Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Forums (
            ForumID INTEGER PRIMARY KEY AUTOINCREMENT,
            ForumName TEXT NOT NULL,
            CreatedBy TEXT NOT NULL,
            CreatedAt TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Creating Messages Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Messages (
            MessageID INTEGER PRIMARY KEY AUTOINCREMENT,
            ForumID INTEGER NOT NULL,
            CreatedBy TEXT NOT NULL,
            Content TEXT NOT NULL,
            CreatedAt TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (ForumID)
            REFERENCES Forums(ForumID)
            ON DELETE CASCADE
        )
    """)

    # Creating Threads Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Threads (
            ThreadID INTEGER PRIMARY KEY AUTOINCREMENT,
            MessageID INTEGER NOT NULL,
            CreatedBy TEXT NOT NULL,
            Content TEXT NOT NULL,
            CreatedAt TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (MessageID)
            REFERENCES Messages(MessageID)
            ON DELETE CASCADE
        )
    """)

    connection.commit()
    connection.close()

    print("Database initialised successfully.")
# ---- Database Connection ----
def getDatabase():
    connection = sqlite3.connect("database.db")
    connection.execute("PRAGMA foreign_keys = ON")
    return connection

# ---- Icon Files ----
@app.route("/icons/<path:filename>")
def iconFiles(filename):
    if filename not in ["DeleteDark.png", "DeleteLight.png", "threadlight.png", "threaddark.png"]:
        return flask.abort(404)
    return flask.send_from_directory("icons", filename)

# ---- Forum Page ----
@app.route("/main")
def main():

    if "user" not in flask.session:
        return flask.redirect("/")
    
    connection = getDatabase()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM Forums")
    forums = cursor.fetchall()
    connection.close()
    return flask.render_template("main.html", forums=forums)

# ---- Admin Panel ----
@app.route("/admin")
def admin():
    if "user" not in flask.session:
        return flask.redirect("/")

    if flask.session.get("admin") != 1:
        return flask.redirect("/main")
    
    # Loading user details
    with open("AuthUser.json", "r") as file:
        userData = json.load(file)
    users = userData["Users"]
    admins = userData["Admin"]
    return flask.render_template(
        "admin.html",
        users=users,
        admins=admins
    )

# ---- Delete User ----
@app.route("/admin/deleteUser/<userEmail>", methods=["POST"])
def deleteUser(userEmail):
    if "user" not in flask.session:
        return flask.redirect("/")

    if flask.session.get("admin") != 1:
        return flask.redirect("/main")

    # Prevent deleting the current admin
    if userEmail == flask.session["user"]:
        return flask.redirect("/admin")

    # Loading user details
    with open("AuthUser.json", "r") as file:
        userData = json.load(file)
    # Checking user exists and is not an admin
    if userEmail not in userData["Users"]:
        return flask.redirect("/admin")

    if userData["Admin"].get(userEmail, 0) == 1:
        return flask.redirect("/admin")
    
    # Deleting user's messages and threads
    connection = getDatabase()
    cursor = connection.cursor()

    try:
        # Delete threads created by the user
        cursor.execute(
            "DELETE FROM Threads WHERE CreatedBy = ?",
            (userEmail,)
        )
        # Delete messages created by the user
        cursor.execute(
            "DELETE FROM Messages WHERE CreatedBy = ?",
            (userEmail,)
        )
        connection.commit()
    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()
    # Removing user from authentication file
    del userData["Users"][userEmail]
    userData["Admin"].pop(userEmail, None)
    with open("AuthUser.json", "w") as file:
        json.dump(userData, file, indent=4)
    return flask.redirect("/admin")

# ---- Selected Forum ----
@app.route("/forum/<int:forumID>")
def forum(forumID):
    if "user" not in flask.session:
        return flask.redirect("/")

    connection = getDatabase()
    cursor = connection.cursor()
    # Getting selected forum
    cursor.execute(
        "SELECT * FROM Forums WHERE ForumID = ?",
        (forumID,)
    )
    selectedForum = cursor.fetchone()
    # Checking forum exists
    if selectedForum is None:
        connection.close()
        return flask.redirect("/main") 

    # Getting messages for selected forum
    cursor.execute(
        "SELECT * FROM Messages WHERE ForumID = ? ORDER BY CreatedAt",
        (forumID,)
    )
    messages = cursor.fetchall()
    # Getting all forums for the sidebar
    cursor.execute("SELECT * FROM Forums")
    forums = cursor.fetchall()

    connection.close()
    return flask.render_template(
        "main.html",
        forums=forums,
        selectedForum=selectedForum,
        messages=messages
    )


# ---- View Threads ----
@app.route("/forum/<int:forumID>/threads/<int:messageID>")
def viewThreads(forumID, messageID):
    if "user" not in flask.session:
        return flask.redirect("/")

    connection = getDatabase()
    cursor = connection.cursor()
    # Checking selected forum
    cursor.execute(
        "SELECT * FROM Forums WHERE ForumID = ?",
        (forumID,)
    )
    selectedForum = cursor.fetchone()
    if selectedForum is None:
        connection.close()
        return flask.redirect("/main")
    
    # Checking selected message
    cursor.execute(
        "SELECT * FROM Messages WHERE MessageID = ? AND ForumID = ?",
        (messageID, forumID)
    )
    selectedMessage = cursor.fetchone()
    if selectedMessage is None:
        connection.close()
        return flask.redirect(f"/forum/{forumID}")
    
    # Getting messages for selected forum
    cursor.execute(
        "SELECT * FROM Messages WHERE ForumID = ? ORDER BY CreatedAt",
        (forumID,)
    )
    messages = cursor.fetchall()
    # Getting threads for selected message
    cursor.execute(
        "SELECT * FROM Threads WHERE MessageID = ? ORDER BY CreatedAt",
        (messageID,)
    )
    threads = cursor.fetchall()
    # Getting all forums for sidebar
    cursor.execute("SELECT * FROM Forums")
    forums = cursor.fetchall()
    connection.close()
    return flask.render_template(
        "main.html",
        forums=forums,
        selectedForum=selectedForum,
        messages=messages,
        selectedMessage=selectedMessage,
        threads=threads
    )

# ---- Create Thread ----
@app.route("/forum/<int:forumID>/threads/<int:messageID>/createThread", methods=["POST"])
def createThread(forumID, messageID):
    if "user" not in flask.session:
        return flask.redirect("/")
    
    threadContent = flask.request.form.get("threadContent", "").strip()
    if not threadContent:
        return flask.redirect(f"/forum/{forumID}/threads/{messageID}")

    # Checking thread length
    if len(threadContent) > 2000:
        return "Thread cannot exceed 2000 characters.", 400

    connection = getDatabase()
    cursor = connection.cursor()
    # Checking selected message exists in forum
    cursor.execute(
        "SELECT MessageID FROM Messages WHERE MessageID = ? AND ForumID = ?",
        (messageID, forumID)
    )
    messageExists = cursor.fetchone()
    if messageExists is None:
        connection.close()
        return flask.redirect(f"/forum/{forumID}")

    # Saving thread
    cursor.execute(
        "INSERT INTO Threads (MessageID, CreatedBy, Content) VALUES (?, ?, ?)",
        (messageID, flask.session["user"], threadContent)
    )
    connection.commit()
    connection.close()
    return flask.redirect(f"/forum/{forumID}/threads/{messageID}")

# ---- Delete Thread ----
@app.route("/deleteThread/<int:threadID>", methods=["POST"])
def deleteThread(threadID):
    if "user" not in flask.session:
        return flask.redirect("/")

    connection = getDatabase()
    cursor = connection.cursor()
    # Getting thread details
    cursor.execute("""
        SELECT Threads.MessageID, Threads.CreatedBy, Messages.ForumID
        FROM Threads
        JOIN Messages ON Threads.MessageID = Messages.MessageID
        WHERE Threads.ThreadID = ?
    """, (threadID,))

    thread = cursor.fetchone()
    if thread is None:
        connection.close()
        return flask.redirect("/main")

    messageID = thread[0]
    threadOwner = thread[1]
    forumID = thread[2]
    # Checking permissions
    if threadOwner != flask.session["user"] and flask.session.get("admin") != 1:
        connection.close()
        return flask.redirect(f"/forum/{forumID}/threads/{messageID}")

    # Deleting thread
    cursor.execute(
        "DELETE FROM Threads WHERE ThreadID = ?",
        (threadID,)
    )
    connection.commit()
    connection.close()
    return flask.redirect(f"/forum/{forumID}/threads/{messageID}")

# ---- Create Message ----
@app.route("/forum/<int:forumID>/createMessage", methods=["POST"])
def createMessage(forumID):
    if "user" not in flask.session:
        return flask.redirect("/")

    messageContent = flask.request.form.get("messageContent", "").strip()
    # Checking message is not empty
    if not messageContent:
        return flask.redirect(f"/forum/{forumID}")

    # Checking message length
    if len(messageContent) > 2000:
        return "Message cannot exceed 2000 characters.", 400
    
    connection = getDatabase()
    cursor = connection.cursor()
    # Checking selected forum exists
    cursor.execute(
        "SELECT ForumID FROM Forums WHERE ForumID = ?",
        (forumID,)
    )
    forumExists = cursor.fetchone()
    if forumExists is None:
        connection.close()
        return flask.redirect("/main")

    # Saving message
    cursor.execute(
        "INSERT INTO Messages (ForumID, CreatedBy, Content) VALUES (?, ?, ?)",
        (forumID, flask.session["user"], messageContent)
    )
    connection.commit()
    connection.close()
    return flask.redirect(f"/forum/{forumID}")

# ---- Delete Message ----
@app.route("/deleteMessage/<int:messageID>", methods=["POST"])
def deleteMessage(messageID):
    if "user" not in flask.session:
        return flask.redirect("/")

    connection = getDatabase()
    cursor = connection.cursor()
    # Getting message details
    cursor.execute(
        "SELECT ForumID, CreatedBy FROM Messages WHERE MessageID = ?",
        (messageID,)
    )
    message = cursor.fetchone()

    # Checking message exists
    if message is None:
        connection.close()
        return flask.redirect("/main")
    
    forumID = message[0]
    messageOwner = message[1]
    # Checking user permissions
    if messageOwner != flask.session["user"] and flask.session.get("admin") != 1:
        connection.close()
        return flask.redirect(f"/forum/{forumID}")
    # Deleting message
    cursor.execute(
        "DELETE FROM Messages WHERE MessageID = ?",
        (messageID,)
    )

    connection.commit()
    connection.close()
    return flask.redirect(f"/forum/{forumID}")


# ---- Create Forum ----
@app.route("/createForum", methods=["POST"])
def createForum():
    if "user" not in flask.session:
        return flask.redirect("/")
    forumName = flask.request.form.get("forumName", "").strip()
    if not forumName:
        return flask.redirect("/main")
    connection = getDatabase()
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO Forums (ForumName, CreatedBy) VALUES (?, ?)",
        (forumName, flask.session["user"])
    )
    connection.commit()
    connection.close()
    return flask.redirect("/main")

# ---- Delete Forum ----
@app.route("/deleteForum/<int:forumID>", methods=["POST"])
def deleteForum(forumID):
    if "user" not in flask.session:
        return flask.redirect("/")

    connection = getDatabase()
    cursor = connection.cursor()
    # Checking if forum exists
    cursor.execute(
        "SELECT CreatedBy FROM Forums WHERE ForumID = ?",
        (forumID,)
    )
    forum = cursor.fetchone()
    if forum is None:
        connection.close()
        return flask.redirect("/main")
    
    # Checking permissions
    forumOwner = forum[0]
    if forumOwner != flask.session["user"] and flask.session.get("admin") != 1:
        connection.close()
        return flask.redirect("/main")
    
    # Deleting forum
    cursor.execute(
        "DELETE FROM Forums WHERE ForumID = ?",
        (forumID,)
    )
    connection.commit()
    connection.close()
    return flask.redirect("/main")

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
    createDatabase()
    app.run(debug=False, use_reloader=False)

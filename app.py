from flask import Flask, request, redirect, session

app = Flask(__name__, static_folder=".", static_url_path="")
app.secret_key = "monsecret"

# ===== ACCUEIL =====
@app.route("/")
def index():
    return app.send_static_file("INDEX.html")


# ===== PAGE LOGIN =====
@app.route("/login")
def login_page():
    return app.send_static_file("login.html")


# ===== TRAITEMENT LOGIN =====
@app.route("/login", methods=["POST"])
def login():

    username = request.form.get("username")
    password = request.form.get("password")

    if username == "admin" and password == "1234":
        session["user"] = username
        return redirect("/dashboard")

    return "Mot de passe incorrect"


# ===== PAGE PROTEGEE =====
@app.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect("/login")

    user = session["user"]

    return f"""
    <h1>Bienvenue {user}</h1>
    <a href="/logout">Déconnexion</a>
    """


# ===== LOGOUT =====
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


app.run(debug=True)
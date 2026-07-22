from flask import Flask, render_template, request, redirect, session
from user import users

app = Flask(__name__)
app.secret_key = "secret123"


@app.route("/")
def login():
    return render_template("login.html")


@app.route("/authenticate", methods=["POST"])
def authenticate():

    username = request.form["username"]
    password = request.form["password"]

    if username in users and users[username]["password"] == password:

        # Authentication Successful
        session["username"] = username
        session["role"] = users[username]["role"]

        if session["role"] == "Admin":
            return redirect("/admin")

        return redirect("/user")

    return "Invalid Username or Password"


@app.route("/admin")
def admin():

    if "role" not in session:
        return redirect("/")

    # Authorization
    if session["role"] != "Admin":
        return "Access Denied (403)"

    return render_template("admin.html",
                           username=session["username"])


@app.route("/user")
def user():

    if "role" not in session:
        return redirect("/")

    return render_template("user.html",
                           username=session["username"])


@app.route("/logout")
def logout():

    session.clear()
    return redirect("/")


# if __name__ == "__main__":
    # app.run(debug=True)
if __name__ == "__main__":
    app.run()
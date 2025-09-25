from flask import Flask, render_template, request, redirect, url_for, session 

from functools import wraps 

import os 

 

app = Flask(__name__) 

 

# Use a secure secret key in production (e.g., from environment variable) 

app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev-secret-key") 

 

# Dummy credentials for demo 

USERNAME = "admin" 

PASSWORD = "1234" 

 

# Simple decorator to protect routes 

def login_required(f): 

    @wraps(f) 

    def decorated_function(*args, **kwargs): 

        if "username" not in session: 

            return redirect(url_for("login")) 

        return f(*args, **kwargs) 

    return decorated_function 

 

@app.route("/") 

def home(): 

    # Redirect to login or dashboard depending on session 

    if "username" in session: 

        return redirect(url_for("dashboard")) 

    return redirect(url_for("login")) 

 

@app.route("/login", methods=["GET", "POST"]) 

def login(): 

    error = None 

    if request.method == "POST": 

        uname = request.form.get("username", "").strip() 

        pwd = request.form.get("password", "").strip() 

 

        if uname == USERNAME and pwd == PASSWORD: 

            session["username"] = uname 

            return redirect(url_for("dashboard")) 

        else: 

            error = "Invalid username or password" 

    return render_template("login.html", error=error) 

 

@app.route("/dashboard") 

@login_required 

def dashboard(): 

    user = session.get("username") 

    return render_template("dashboard.html", user=user) 

 

@app.route("/logout") 

def logout(): 

    session.pop("username", None) 

    return redirect(url_for("login")) 

 

# Example of another protected route 

@app.route("/profile") 

@login_required 

def profile(): 

    user = session.get("username") 

    # Simple page to show how multiple routes can be protected 

    return f"<h2>Profile page for {user}</h2><p><a href='{url_for('dashboard')}'>Back</a></p>" 

 

if __name__ == "__main__": 

    # Debug True for development only 

    app.run(debug=True) 
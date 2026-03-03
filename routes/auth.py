from flask import Blueprint, render_template, request, redirect, url_for, session
import json
from werkzeug.security import check_password_hash


auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    erro = None

    if request.method == "POST":
        username = request.form["username"].lower()
        password = request.form["password"]

        with open("info.json") as f:
            info = json.load(f)

        if username == info["username"].lower() and check_password_hash(info["password"], password):
            session["logged_in"] = True
            return redirect(url_for("admin.admin_dashboard"))
        else:
            erro = "Credenciais inválidas, tente novamente."

    return render_template("login.html", erro=erro)


@auth_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("public.index"))

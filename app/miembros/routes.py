from flask import render_template, request, redirect, url_for
from flask_login import login_required
from app.extensions import db
from app.miembros import bp_miembros
from app.miembros.models import Miembro

@bp_miembros.route("/")
@login_required
def index():
    miembros = Miembro.query.all()
    return render_template(
        "miembros/index.html",
        miembros=miembros
    )

@bp_miembros.route("/create", methods=["GET", "POST"])
@login_required
def create():
    if request.method == "POST":
        nombre = request.form.get("nombre")
        email = request.form.get("email")
        miembro = Miembro(
            nombre=nombre,
            email=email
        )
        db.session.add(miembro)
        db.session.commit()
        return redirect(
            url_for("bp_miembros.index")
        )
    return render_template(
        "miembros/create.html"
    )
@bp_miembros.route("/update/<int:id>", methods=["GET", "POST"])
@login_required
def update(id):
    miembro = Miembro.query.get_or_404(id)
    if request.method == "POST":
        miembro.nombre = request.form.get("nombre")
        miembro.email = request.form.get("email")
        db.session.commit()
        return redirect(
            url_for("bp_miembros.index")
        )
    return render_template(
        "miembros/update.html",
        miembro=miembro
    )

@bp_miembros.route("/delete/<int:id>")
@login_required
def delete(id):
    miembro = Miembro.query.get_or_404(id)
    db.session.delete(miembro)
    db.session.commit()
    return redirect(
        url_for("bp_miembros.index")
    )
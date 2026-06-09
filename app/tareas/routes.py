from flask import render_template, request, redirect, url_for
from flask_login import login_required

from app.extensions import db
from app.tareas import bp_tareas
from app.tareas.models import Tarea


@bp_tareas.route("/")
@login_required
def index():

    tareas = Tarea.query.all()

    return render_template(
        "tareas/index.html",
        tareas=tareas
    )


@bp_tareas.route("/create", methods=["GET", "POST"])
@login_required
def create():

    if request.method == "POST":

        descripcion = request.form.get("descripcion")

        completado = (
            True if "completado" in request.form
            else False
        )

        tarea = Tarea(
            descripcion=descripcion,
            completado=completado
        )

        db.session.add(tarea)

        db.session.commit()

        return redirect(
            url_for("bp_tareas.index")
        )

    return render_template(
        "tareas/create.html"
    )


@bp_tareas.route("/update/<int:id>", methods=["GET", "POST"])
@login_required
def update(id):

    tarea = Tarea.query.get_or_404(id)

    if request.method == "POST":

        tarea.descripcion = request.form.get("descripcion")

        tarea.completado = (
            True if "completado" in request.form
            else False
        )

        db.session.commit()

        return redirect(
            url_for("bp_tareas.index")
        )

    return render_template(
        "tareas/update.html",
        tarea=tarea
    )


@bp_tareas.route("/delete/<int:id>")
@login_required
def delete(id):

    tarea = Tarea.query.get_or_404(id)

    db.session.delete(tarea)

    db.session.commit()

    return redirect(
        url_for("bp_tareas.index")
    )
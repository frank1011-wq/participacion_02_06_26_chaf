from flask import Blueprint

bp_tareas = Blueprint(
    'bp_tareas',
    __name__,
    template_folder='templates'
)

from app.tareas import routes
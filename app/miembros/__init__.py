from flask import Blueprint

bp_miembros = Blueprint(
    'bp_miembros',
    __name__,
    template_folder='templates'
)

from app.miembros import routes
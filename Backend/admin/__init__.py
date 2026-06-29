from flask import Blueprint


admin_bp = Blueprint("admin", __name__, url_prefix="/admin")

from . import dashboard, experience, login, messages, profiles, projects, skills, upload  

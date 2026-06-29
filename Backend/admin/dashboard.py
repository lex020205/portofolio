from flask import flash, redirect, render_template, url_for
from flask_login import current_user, login_required

from Backend.admin import admin_bp
from Backend.extensions import db
from config import Config
from model import ContactMessage, Experience, Project, Skill


@admin_bp.route("/")
def admin_index():
	if current_user.is_authenticated:
		return redirect(url_for("admin.dashboard"))
	return redirect(url_for("admin.login"))


@admin_bp.route("/dashboard")
@login_required
def dashboard():
	stats = {"skills": 0, "experiences": 0, "projects": 0, "messages": 0}

	if Config.DATABASE_CONFIGURED:
		try:
			stats["skills"] = db.session.execute(db.select(db.func.count(Skill.id))).scalar() or 0
			stats["experiences"] = db.session.execute(db.select(db.func.count(Experience.id))).scalar() or 0
			stats["projects"] = db.session.execute(db.select(db.func.count(Project.id))).scalar() or 0
			stats["messages"] = db.session.execute(db.select(db.func.count(ContactMessage.id))).scalar() or 0
		except Exception as exc:
			flash(f"Gagal mengambil statistik database: {exc}", "danger")

	return render_template("admin/dashboard.html", stats=stats)

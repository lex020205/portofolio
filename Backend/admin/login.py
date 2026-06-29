from flask import flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required, login_user, logout_user

from Backend.admin import admin_bp
from Backend.extensions import db
from config import Config
from model import AdminUser


@admin_bp.route("/login", methods=["GET", "POST"])
def login():
	if current_user.is_authenticated:
		return redirect(url_for("admin.dashboard"))

	if not Config.DATABASE_CONFIGURED:
		flash("Database belum dikonfigurasi.", "danger")
		return render_template("admin/login.html")

	if request.method == "POST":
		identity = request.form.get("identity", "").strip()
		password = request.form.get("password", "")

		if not identity or not password:
			flash("Username/email dan password harus diisi.", "danger")
			return render_template("admin/login.html")

		user = db.session.execute(
			db.select(AdminUser).where((AdminUser.username == identity) | (AdminUser.email == identity))
		).scalar_one_or_none()

		if user and user.check_password(password):
			if not user.is_active:
				flash("Akun admin tidak aktif.", "warning")
				return render_template("admin/login.html")
			login_user(user)
			flash("Berhasil login sebagai admin.", "success")
			return redirect(url_for("admin.dashboard"))

		flash("Username/email atau password salah.", "danger")

	return render_template("admin/login.html")


@admin_bp.route("/logout")
@login_required
def logout():
	logout_user()
	flash("Anda telah berhasil logout.", "success")
	return redirect(url_for("admin.login"))

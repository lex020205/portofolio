from flask import flash, redirect, render_template, url_for
from flask_login import login_required

from Backend.admin import admin_bp
from Backend.admin._shared import commit_changes, database_redirect, delete_record
from Backend.admin.upload import save_uploaded_file
from Backend.extensions import db
from forms import ExperienceForm
from model import Experience


def _render_page(form=None, experience=None):
	experiences = db.session.execute(db.select(Experience).order_by(Experience.display_order)).scalars().all()
	if form is None:
		form = ExperienceForm()
	return render_template("admin/experience.html", experiences=experiences, form=form, experience=experience)


@admin_bp.route("/experience")
@login_required
def experience():
	blocked = database_redirect("admin.dashboard", "Database belum dikonfigurasi.")
	if blocked:
		return blocked
	return _render_page()


@admin_bp.route("/experience/create", methods=["GET", "POST"])
@login_required
def experience_create():
	blocked = database_redirect("admin.dashboard", "Database belum dikonfigurasi.")
	if blocked:
		return blocked

	form = ExperienceForm()
	if form.validate_on_submit():
		image_url = form.image_url.data
		image_public_id = None
		if form.image_file.data:
			try:
				uploaded = save_uploaded_file(form.image_file.data, "experiences")
				image_url = uploaded["url"]
				image_public_id = uploaded["public_id"]
			except ValueError as exc:
				flash(str(exc), "danger")
				return _render_page(form=form)

		experience = Experience(
			role=form.role.data,
			organization=form.organization.data,
			location=form.location.data,
			start_date=form.start_date.data,
			end_date=form.end_date.data,
			is_current=bool(form.is_current.data),
			description=form.description.data,
			image_url=image_url,
			image_public_id=image_public_id,
			display_order=form.display_order.data or 0,
			is_active=bool(form.is_active.data),
		)
		db.session.add(experience)
		if commit_changes("Experience dibuat."):
			return redirect(url_for("admin.experience"))

	return _render_page(form=form)


@admin_bp.route("/experience/<int:item_id>/edit", methods=["GET", "POST"])
@login_required
def experience_edit(item_id):
	blocked = database_redirect("admin.dashboard", "Database belum dikonfigurasi.")
	if blocked:
		return blocked

	experience = db.session.get(Experience, item_id)
	if not experience:
		flash("Experience tidak ditemukan.", "warning")
		return redirect(url_for("admin.experience"))

	form = ExperienceForm(obj=experience)
	if form.validate_on_submit():
		experience.role = form.role.data
		experience.organization = form.organization.data
		experience.location = form.location.data
		experience.start_date = form.start_date.data
		experience.end_date = form.end_date.data
		experience.is_current = bool(form.is_current.data)
		experience.description = form.description.data
		experience.image_url = form.image_url.data
		if form.image_file.data:
			try:
				uploaded = save_uploaded_file(form.image_file.data, "experiences")
				experience.image_url = uploaded["url"]
				experience.image_public_id = uploaded["public_id"]
			except ValueError as exc:
				flash(str(exc), "danger")
				return _render_page(form=form, experience=experience)
		experience.display_order = form.display_order.data or 0
		experience.is_active = bool(form.is_active.data)
		if commit_changes("Experience diperbarui."):
			return redirect(url_for("admin.experience"))

	return _render_page(form=form, experience=experience)


@admin_bp.route("/experience/<int:item_id>/delete", methods=["POST"])
@login_required
def experience_delete(item_id):
	blocked = database_redirect("admin.dashboard", "Database belum dikonfigurasi.")
	if blocked:
		return blocked

	experience = db.session.get(Experience, item_id)
	if not experience:
		flash("Experience tidak ditemukan.", "warning")
		return redirect(url_for("admin.experience"))

	delete_record(experience, "Experience dihapus.")
	return redirect(url_for("admin.experience"))

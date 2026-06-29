from flask import flash, redirect, render_template, url_for
from flask_login import login_required

from Backend.admin import admin_bp
from Backend.admin._shared import commit_changes, database_redirect, delete_record
from Backend.admin.upload import save_uploaded_file
from Backend.extensions import db
from forms import SkillForm
from model import Skill


def _render_page(form=None, skill=None):
	skills = db.session.execute(db.select(Skill).order_by(Skill.display_order)).scalars().all()
	if form is None:
		form = SkillForm()
	return render_template("admin/skills.html", skills=skills, form=form, skill=skill)


@admin_bp.route("/skills")
@login_required
def skills():
	blocked = database_redirect("admin.dashboard", "Database belum dikonfigurasi.")
	if blocked:
		return blocked
	return _render_page()


@admin_bp.route("/skills/create", methods=["GET", "POST"])
@login_required
def skills_create():
	blocked = database_redirect("admin.dashboard", "Database belum dikonfigurasi.")
	if blocked:
		return blocked

	form = SkillForm()
	if form.validate_on_submit():
		image_url = form.image_url.data
		image_public_id = None
		if form.image_file.data:
			try:
				uploaded = save_uploaded_file(form.image_file.data, "skills")
				image_url = uploaded["url"]
				image_public_id = uploaded["public_id"]
			except ValueError as exc:
				flash(str(exc), "danger")
				return _render_page(form=form)

		skill = Skill(
			name=form.name.data,
			category=form.category.data,
			level=form.level.data,
			icon=form.icon.data,
			image_url=image_url,
			image_public_id=image_public_id,
			description=form.description.data,
			display_order=form.display_order.data or 0,
			is_active=bool(form.is_active.data),
		)
		db.session.add(skill)
		if commit_changes("Skill dibuat."):
			return redirect(url_for("admin.skills"))

	return _render_page(form=form)


@admin_bp.route("/skills/<int:item_id>/edit", methods=["GET", "POST"])
@login_required
def skills_edit(item_id):
	blocked = database_redirect("admin.dashboard", "Database belum dikonfigurasi.")
	if blocked:
		return blocked

	skill = db.session.get(Skill, item_id)
	if not skill:
		flash("Skill tidak ditemukan.", "warning")
		return redirect(url_for("admin.skills"))

	form = SkillForm(obj=skill)
	if form.validate_on_submit():
		skill.name = form.name.data
		skill.category = form.category.data
		skill.level = form.level.data
		skill.icon = form.icon.data
		skill.image_url = form.image_url.data
		if form.image_file.data:
			try:
				uploaded = save_uploaded_file(form.image_file.data, "skills")
				skill.image_url = uploaded["url"]
				skill.image_public_id = uploaded["public_id"]
			except ValueError as exc:
				flash(str(exc), "danger")
				return _render_page(form=form, skill=skill)
		skill.description = form.description.data
		skill.display_order = form.display_order.data or 0
		skill.is_active = bool(form.is_active.data)
		if commit_changes("Skill diperbarui."):
			return redirect(url_for("admin.skills"))

	return _render_page(form=form, skill=skill)


@admin_bp.route("/skills/<int:item_id>/delete", methods=["POST"])
@login_required
def skills_delete(item_id):
	blocked = database_redirect("admin.dashboard", "Database belum dikonfigurasi.")
	if blocked:
		return blocked

	skill = db.session.get(Skill, item_id)
	if not skill:
		flash("Skill tidak ditemukan.", "warning")
		return redirect(url_for("admin.skills"))

	delete_record(skill, "Skill dihapus.")
	return redirect(url_for("admin.skills"))

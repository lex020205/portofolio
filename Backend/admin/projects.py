from flask import flash, redirect, render_template, url_for
from flask_login import login_required

from Backend.admin import admin_bp
from Backend.admin._shared import commit_changes, database_redirect, delete_record
from Backend.admin.upload import save_uploaded_file
from Backend.extensions import db
from forms import ProjectForm
from model import Project


def _render_page(form=None, project=None):
	projects = db.session.execute(db.select(Project).order_by(Project.display_order)).scalars().all()
	if form is None:
		form = ProjectForm()
	return render_template("admin/projects.html", projects=projects, form=form, project=project)


@admin_bp.route("/projects")
@login_required
def projects():
	blocked = database_redirect("admin.dashboard", "Database belum dikonfigurasi.")
	if blocked:
		return blocked
	return _render_page()


@admin_bp.route("/projects/create", methods=["GET", "POST"])
@login_required
def projects_create():
	blocked = database_redirect("admin.dashboard", "Database belum dikonfigurasi.")
	if blocked:
		return blocked

	form = ProjectForm()
	if form.validate_on_submit():
		image_url = form.image_url.data
		image_public_id = None
		if form.image_file.data:
			try:
				uploaded = save_uploaded_file(form.image_file.data, "projects")
				image_url = uploaded["url"]
				image_public_id = uploaded["public_id"]
			except ValueError as exc:
				flash(str(exc), "danger")
				return _render_page(form=form)

		project = Project(
			title=form.title.data,
			slug=form.slug.data,
			short_description=form.short_description.data,
			full_description=form.full_description.data,
			technologies=form.technologies.data,
			role=form.role.data,
			github_url=form.github_url.data,
			live_url=form.live_url.data,
			image_url=image_url,
			image_public_id=image_public_id,
			is_featured=bool(form.is_featured.data),
			is_published=bool(form.is_published.data),
			display_order=form.display_order.data or 0,
		)
		db.session.add(project)
		if commit_changes("Project dibuat."):
			return redirect(url_for("admin.projects"))

	return _render_page(form=form)


@admin_bp.route("/projects/<int:item_id>/edit", methods=["GET", "POST"])
@login_required
def projects_edit(item_id):
	blocked = database_redirect("admin.dashboard", "Database belum dikonfigurasi.")
	if blocked:
		return blocked

	project = db.session.get(Project, item_id)
	if not project:
		flash("Project tidak ditemukan.", "warning")
		return redirect(url_for("admin.projects"))

	form = ProjectForm(obj=project)
	if form.validate_on_submit():
		project.title = form.title.data
		project.slug = form.slug.data
		project.short_description = form.short_description.data
		project.full_description = form.full_description.data
		project.technologies = form.technologies.data
		project.role = form.role.data
		project.github_url = form.github_url.data
		project.live_url = form.live_url.data
		project.image_url = form.image_url.data
		if form.image_file.data:
			try:
				uploaded = save_uploaded_file(form.image_file.data, "projects")
				project.image_url = uploaded["url"]
				project.image_public_id = uploaded["public_id"]
			except ValueError as exc:
				flash(str(exc), "danger")
				return _render_page(form=form, project=project)
		project.is_featured = bool(form.is_featured.data)
		project.is_published = bool(form.is_published.data)
		project.display_order = form.display_order.data or 0
		if commit_changes("Project diperbarui."):
			return redirect(url_for("admin.projects"))

	return _render_page(form=form, project=project)


@admin_bp.route("/projects/<int:item_id>/delete", methods=["POST"])
@login_required
def projects_delete(item_id):
	blocked = database_redirect("admin.dashboard", "Database belum dikonfigurasi.")
	if blocked:
		return blocked

	project = db.session.get(Project, item_id)
	if not project:
		flash("Project tidak ditemukan.", "warning")
		return redirect(url_for("admin.projects"))

	delete_record(project, "Project dihapus.")
	return redirect(url_for("admin.projects"))

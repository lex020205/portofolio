from flask import flash, redirect, render_template, request, url_for
from flask_login import login_required

from Backend.admin import admin_bp
from Backend.admin._shared import commit_changes, database_redirect
from Backend.admin.upload import save_uploaded_file
from Backend.extensions import db
from forms import ProfileForm
from model import Profile


@admin_bp.route("/profiles", methods=["GET", "POST"])
@login_required
def profiles():
	blocked = database_redirect("admin.dashboard", "Database belum dikonfigurasi.")
	if blocked:
		return blocked

	profile = db.session.execute(db.select(Profile)).scalars().first()
	form = ProfileForm(obj=profile)

	if request.method == "POST" and form.validate_on_submit():
		if not profile:
			profile = Profile()
			db.session.add(profile)

		profile.name = form.name.data
		profile.professional_title = form.professional_title.data
		profile.short_bio = form.short_bio.data
		profile.about = form.about.data
		profile.phone = form.phone.data
		profile.location = form.location.data
		profile.instagram_url = form.instagram_url.data
		profile.github_url = form.github_url.data
		profile.linkedin_url = form.linkedin_url.data
		profile.tiktok_url = form.tiktok_url.data
		profile.cv_url = form.cv_url.data
		if form.cv_file.data:
			try:
				uploaded = save_uploaded_file(
					form.cv_file.data,
					"cv",
					allowed_extensions={"jpg", "jpeg"},
				)
				profile.cv_url = uploaded["url"]
			except ValueError as exc:
				flash(str(exc), "danger")
				return render_template("admin/profiles.html", form=form, profile=profile)
		profile.profile_image_url = form.profile_image_url.data
		if form.profile_image_file.data:
			try:
				uploaded = save_uploaded_file(form.profile_image_file.data, "profiles")
				profile.profile_image_url = uploaded["url"]
				profile.profile_image_public_id = uploaded["public_id"]
			except ValueError as exc:
				flash(str(exc), "danger")
				return render_template("admin/profiles.html", form=form, profile=profile)

		if commit_changes("Profile berhasil disimpan."):
			return redirect(url_for("admin.profiles"))

	return render_template("admin/profiles.html", form=form, profile=profile)

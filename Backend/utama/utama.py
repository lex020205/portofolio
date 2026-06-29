from pathlib import Path
from urllib.request import Request, urlopen

from flask import Response, abort, current_app, flash, redirect, render_template, request, send_from_directory, url_for

from Backend.admin.upload import clean_media_url, cv_filename_from_url, is_allowed_cv_source
from Backend.email_service import send_contact_email
from Backend.extensions import db
from Backend.utama import utama_bp
from config import Config
from forms import ContactForm
from model import ContactMessage, Experience, Profile, Project, Skill


@utama_bp.route("/")
def index():
	profile = None
	skills = []
	experiences = []
	projects = []
	contact_form = ContactForm()

	if Config.DATABASE_CONFIGURED:
		try:
			profile = db.session.execute(db.select(Profile)).scalars().first()
			skills = db.session.execute(
				db.select(Skill).where(Skill.is_active.is_(True)).order_by(Skill.display_order)
			).scalars().all()
			experiences = db.session.execute(
				db.select(Experience).where(Experience.is_active.is_(True)).order_by(Experience.display_order)
			).scalars().all()
			projects = db.session.execute(
				db.select(Project).where(Project.is_published.is_(True)).order_by(Project.display_order)
			).scalars().all()
		except Exception:
			profile = None
			skills = []
			experiences = []
			projects = []

	cv_download_url = url_for("utama.download_cv") if profile and profile.cv_url else None

	return render_template(
		"utama/index.html",
		profile=profile,
		cv_download_url=cv_download_url,
		skills=skills,
		experiences=experiences,
		projects=projects,
		contact_form=contact_form,
	)


@utama_bp.route("/contact", methods=["POST"])
def contact():
	if not Config.DATABASE_CONFIGURED:
		flash("Database belum dikonfigurasi. Pesan tidak dapat disimpan.", "danger")
		return redirect(url_for("utama.index"))

	form = ContactForm()
	if form.validate_on_submit():
		name = form.name.data
		email = form.email.data
		subject = form.subject.data
		message = form.message.data
	else:
		name = request.form.get("name", "")
		email = request.form.get("email", "")
		subject = request.form.get("subject", "")
		message = request.form.get("message", "")

	try:
		contact_message = ContactMessage(name=name, email=email, subject=subject, message=message)
		db.session.add(contact_message)
		email_sent, email_result = send_contact_email(name, email, subject, message)
		contact_message.email_sent = email_sent
		if not email_sent:
			contact_message.email_error = email_result
		db.session.commit()
		if email_sent:
			flash("Pesan berhasil dikirim ke email. Terima kasih.", "success")
		else:
			flash("Pesan tersimpan, tetapi email belum terkirim. Cek konfigurasi Resend.", "warning")
	except Exception as exc:
		db.session.rollback()
		flash(f"Gagal menyimpan pesan: {exc}", "danger")

	return redirect(url_for("utama.index"))


@utama_bp.route("/download/cv")
def download_cv():
	if not Config.DATABASE_CONFIGURED:
		abort(404)

	try:
		profile = db.session.execute(db.select(Profile)).scalars().first()
	except Exception:
		abort(404)

	if not profile or not profile.cv_url:
		abort(404)

	cv_url = clean_media_url(profile.cv_url)
	if not is_allowed_cv_source(cv_url):
		abort(404)

	download_name = cv_filename_from_url(cv_url)

	if "/static/" in cv_url:
		relative_path = cv_url.split("/static/", 1)[-1]
		static_path = Path(relative_path)
		return send_from_directory(
			Path(current_app.static_folder) / static_path.parent,
			static_path.name,
			as_attachment=True,
			download_name=download_name,
		)

	try:
		remote_request = Request(cv_url, headers={"User-Agent": "Mozilla/5.0"})
		with urlopen(remote_request, timeout=30) as remote:
			content = remote.read()
			content_type = remote.headers.get("Content-Type", "image/jpeg")
	except Exception:
		abort(404)

	return Response(
		content,
		mimetype=content_type,
		headers={"Content-Disposition": f'attachment; filename="{download_name}"'},
	)

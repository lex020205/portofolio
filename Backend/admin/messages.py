from flask import flash, redirect, render_template, request, url_for
from flask_login import login_required

from Backend.admin import admin_bp
from Backend.admin._shared import database_redirect, delete_record
from Backend.extensions import db
from model import ContactMessage


@admin_bp.route("/messages")
@login_required
def messages():
	blocked = database_redirect("admin.dashboard", "Database belum dikonfigurasi.")
	if blocked:
		return blocked
	messages = db.session.execute(db.select(ContactMessage).order_by(ContactMessage.created_at.desc())).scalars().all()
	return render_template("admin/messages.html", messages=messages)


@admin_bp.route("/messages/<int:item_id>/delete", methods=["POST"])
@login_required
def messages_delete(item_id):
	blocked = database_redirect("admin.dashboard", "Database belum dikonfigurasi.")
	if blocked:
		return blocked

	message = db.session.get(ContactMessage, item_id)
	if not message:
		flash("Message tidak ditemukan.", "warning")
		return redirect(url_for("admin.messages"))

	delete_record(message, "Message dihapus.")
	return redirect(url_for("admin.messages"))


@admin_bp.route("/messages/<int:item_id>/status", methods=["POST"])
@login_required
def messages_status(item_id):
	blocked = database_redirect("admin.dashboard", "Database belum dikonfigurasi.")
	if blocked:
		return blocked

	message = db.session.get(ContactMessage, item_id)
	if not message:
		flash("Message tidak ditemukan.", "warning")
		return redirect(url_for("admin.messages"))

	message.status = request.form.get("status") or message.status
	try:
		db.session.commit()
		flash("Status pesan diperbarui.", "success")
	except Exception as exc:
		db.session.rollback()
		flash(f"Gagal memperbarui status pesan: {exc}", "danger")

	return redirect(url_for("admin.messages"))

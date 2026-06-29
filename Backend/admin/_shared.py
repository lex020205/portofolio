from flask import flash, redirect, url_for

from Backend.extensions import db
from config import Config


def database_redirect(endpoint, message):
	if Config.DATABASE_CONFIGURED:
		return None
	flash(message, "danger")
	return redirect(url_for(endpoint))


def commit_changes(success_message):
	try:
		db.session.commit()
		flash(success_message, "success")
		return True
	except Exception as exc:
		db.session.rollback()
		flash(f"Gagal menyimpan data: {exc}", "danger")
		return False


def delete_record(instance, success_message):
	try:
		db.session.delete(instance)
		db.session.commit()
		flash(success_message, "success")
		return True
	except Exception as exc:
		db.session.rollback()
		flash(f"Gagal menghapus data: {exc}", "danger")
		return False

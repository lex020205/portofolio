import re
from pathlib import Path
from urllib.parse import urlparse
from uuid import uuid4

from flask import current_app, jsonify, request, url_for
from flask_login import login_required
from werkzeug.utils import secure_filename

from Backend.admin import admin_bp
from config import Config

try:
	from cloudinary import config as cloudinary_config
	from cloudinary.uploader import upload as cloudinary_upload
except Exception:
	cloudinary_config = None
	cloudinary_upload = None


def _configure_cloudinary():
	if cloudinary_config and Config.CLOUDINARY_CONFIGURED:
		cloudinary_config(
			cloud_name=Config.CLOUDINARY_CLOUD_NAME,
			api_key=Config.CLOUDINARY_API_KEY,
			api_secret=Config.CLOUDINARY_API_SECRET,
		)


def _extension(filename):
	return filename.rsplit(".", 1)[1].lower() if "." in filename else ""


def clean_media_url(url):
	"""Remove Cloudinary download flags from stored URLs."""
	if not url:
		return url
	return re.sub(r"/fl_attachment(?::[^/]+)?/", "/", url)


def cv_filename_from_url(url, default="CV.jpg"):
	if not url:
		return default
	filename = Path(urlparse(clean_media_url(url)).path).name
	return filename if filename and "." in filename else default


def is_allowed_cv_source(url):
	if not url:
		return False
	if url.startswith("/static/") or "/static/" in url:
		return True
	hostname = urlparse(url).hostname or ""
	return hostname.endswith("cloudinary.com")


def attachment_url(url, filename="CV.jpg"):
	"""Force browser download for Cloudinary files."""
	if not url or "res.cloudinary.com" not in url or "/upload/" not in url:
		return url
	if "fl_attachment" in url:
		return url
	flag = f"fl_attachment:{filename}" if filename else "fl_attachment"
	return url.replace("/upload/", f"/upload/{flag}/", 1)


def save_uploaded_file(file_storage, folder="portfolio", allowed_extensions=None, resource_type="auto"):
	"""Upload to Cloudinary when configured, otherwise save under Frontend/uploads."""
	if not file_storage or not file_storage.filename:
		return None

	allowed_extensions = allowed_extensions or {"jpg", "jpeg", "png", "webp", "gif", "svg"}
	extension = _extension(file_storage.filename)
	if extension not in allowed_extensions:
		raise ValueError("Format file tidak didukung.")

	filename = secure_filename(file_storage.filename)
	stem = Path(filename).stem or "upload"
	public_id = f"{stem}-{uuid4().hex[:10]}"
	cloudinary_public_id = public_id
	if resource_type == "raw":
		cloudinary_public_id = f"{public_id}.{extension}"

	if Config.CLOUDINARY_CONFIGURED and cloudinary_upload:
		_configure_cloudinary()
		upload_options = {
			"folder": f"portfolio/{folder}",
			"public_id": cloudinary_public_id,
			"resource_type": resource_type,
		}
		if resource_type == "raw":
			upload_options["access_mode"] = "public"
		result = cloudinary_upload(file_storage, **upload_options)
		file_url = result.get("secure_url") or result.get("url")
		return {
			"url": file_url,
			"download_url": attachment_url(file_url, secure_filename(file_storage.filename)),
			"public_id": result.get("public_id"),
		}

	local_folder = Path(current_app.static_folder) / "uploads" / folder
	local_folder.mkdir(parents=True, exist_ok=True)
	local_name = f"{public_id}.{extension}"
	file_storage.save(local_folder / local_name)
	local_url = url_for("static", filename=f"uploads/{folder}/{local_name}")
	return {
		"url": local_url,
		"download_url": local_url,
		"public_id": f"local/{folder}/{local_name}",
	}


@admin_bp.route("/upload", methods=["POST"])
@login_required
def upload_file():
	file_storage = request.files.get("file")
	if not file_storage or not file_storage.filename:
		return jsonify({"error": "file_required"}), 400

	try:
		result = save_uploaded_file(
			file_storage,
			request.form.get("folder", "portfolio"),
			resource_type=request.form.get("resource_type", "auto"),
		)
	except ValueError as exc:
		return jsonify({"error": str(exc)}), 400

	return jsonify(result), 200

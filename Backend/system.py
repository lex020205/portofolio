from flask import jsonify, request
from sqlalchemy import text

from Backend.extensions import db
from config import Config


def register_system_routes(app):
	@app.route("/health")
	def health():
		response = {
			"status": "ok",
			"database": "not_configured",
			"cloudinary_configured": Config.CLOUDINARY_CONFIGURED,
			"resend_configured": Config.RESEND_CONFIGURED,
		}

		if not Config.DATABASE_CONFIGURED:
			return jsonify(response), 200

		try:
			result = db.session.execute(text("SELECT 1")).scalar_one_or_none()
			response["database"] = "connected" if result == 1 else "error"
			return jsonify(response), 200 if response["database"] == "connected" else 503
		except Exception:
			response["database"] = "error"
			return jsonify(response), 503

	@app.errorhandler(404)
	def not_found(_error):
		return jsonify({"error": "not_found", "path": request.path}), 404

	@app.errorhandler(500)
	def server_error(_error):
		return jsonify({"error": "internal_server_error"}), 500

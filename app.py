import os

from flask import Flask

from Backend.admin import admin_bp
from Backend.cli import register_cli_commands
from Backend.extensions import csrf, db, login_manager
from Backend.system import register_system_routes
from Backend.utama import utama_bp
from config import Config
from model import AdminUser


def create_app():
	app = Flask(__name__, template_folder="Frontend", static_folder="Frontend", static_url_path="/static")
	app.config.from_object(Config)

	if not app.config.get("SECRET_KEY"):
		app.config["SECRET_KEY"] = os.environ.get("FLASK_SECRET_KEY") or os.urandom(24)
	app.config["DEBUG"] = Config.FLASK_DEBUG
	app.config["MAX_CONTENT_LENGTH"] = getattr(Config, "MAX_CONTENT_LENGTH", None)

	if Config.DATABASE_CONFIGURED:
		db_url = Config.build_database_url()
		if db_url is not None:
			if hasattr(db_url, "render_as_string"):
				app.config["SQLALCHEMY_DATABASE_URI"] = db_url.render_as_string(hide_password=False)
			else:
				app.config["SQLALCHEMY_DATABASE_URI"] = str(db_url)
			app.config["SQLALCHEMY_ENGINE_OPTIONS"] = Config.get_engine_options()

	login_manager.init_app(app)
	csrf.init_app(app)
	if Config.DATABASE_CONFIGURED:
		db.init_app(app)

	login_manager.login_view = "admin.login"
	login_manager.login_message = "Silakan login untuk mengakses halaman admin."
	login_manager.login_message_category = "warning"

	@login_manager.user_loader
	def load_user(user_id):
		if not Config.DATABASE_CONFIGURED:
			return None
		try:
			return db.session.get(AdminUser, int(user_id))
		except Exception:
			return None

	app.register_blueprint(utama_bp)
	app.register_blueprint(admin_bp)
	register_system_routes(app)
	register_cli_commands(app)

	return app


app = create_app()


if __name__ == "__main__":
	app.run(debug=Config.FLASK_DEBUG)

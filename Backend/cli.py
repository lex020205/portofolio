import click
from sqlalchemy import text

from Backend.email_service import send_contact_email
from Backend.extensions import db
from config import Config
from model import AdminUser

try:
	from cloudinary import config as cloudinary_config
	from cloudinary.uploader import upload as cloudinary_upload
except Exception:
	cloudinary_config = None
	cloudinary_upload = None


def register_cli_commands(app):
	@app.cli.command("check-config")
	def check_config():
		click.echo(f"Database configured: {Config.DATABASE_CONFIGURED}")
		click.echo(f"Cloudinary configured: {Config.CLOUDINARY_CONFIGURED}")
		click.echo(f"Resend configured: {Config.RESEND_CONFIGURED}")
		click.echo(f"Secret key configured: {bool(Config.SECRET_KEY)}")

	@app.cli.command("init-db")
	def init_db():
		if not Config.DATABASE_CONFIGURED:
			click.echo("Database is not configured. Fill TiDB credentials in .env before running this command.")
			return

		with app.app_context():
			db.create_all()
		click.echo("Database initialized (create_all executed).")

	@app.cli.command("upgrade-db")
	def upgrade_db():
		if not Config.DATABASE_CONFIGURED:
			click.echo("Database is not configured. Fill TiDB credentials in .env before running this command.")
			return

		statements = [
			"ALTER TABLE profiles ADD COLUMN linkedin_url VARCHAR(512)",
			"ALTER TABLE profiles ADD COLUMN tiktok_url VARCHAR(512)",
			"ALTER TABLE profiles ADD COLUMN cv_url VARCHAR(1024)",
			"ALTER TABLE profiles ADD COLUMN profile_image_public_id VARCHAR(512)",
			"ALTER TABLE skills ADD COLUMN image_url VARCHAR(1024)",
			"ALTER TABLE skills ADD COLUMN image_public_id VARCHAR(512)",
			"ALTER TABLE experiences ADD COLUMN image_url VARCHAR(1024)",
			"ALTER TABLE experiences ADD COLUMN image_public_id VARCHAR(512)",
		]

		with app.app_context():
			for statement in statements:
				try:
					db.session.execute(text(statement))
					db.session.commit()
					click.echo(f"OK: {statement}")
				except Exception as exc:
					db.session.rollback()
					if "Duplicate column" in str(exc) or "1060" in str(exc):
						click.echo(f"SKIP: {statement}")
					else:
						click.echo(f"ERROR: {statement} -> {exc}")

	@app.cli.command("create-admin")
	def create_admin():
		if not Config.DATABASE_CONFIGURED:
			click.echo("Database is not configured.")
			return

		email = Config.ADMIN_EMAIL
		password = Config.ADMIN_PASSWORD
		username = Config.ADMIN_USERNAME or "admin"

		if not email or not password:
			click.echo("Error: ADMIN_EMAIL and ADMIN_PASSWORD must be configured in .env")
			return

		with app.app_context():
			existing = db.session.execute(
				db.select(AdminUser).where((AdminUser.username == username) | (AdminUser.email == email))
			).scalar_one_or_none()
			if existing:
				click.echo(f"Admin user with username '{username}' or email '{email}' already exists.")
				return

			admin = AdminUser(username=username, email=email, is_active=True)
			admin.set_password(password)
			db.session.add(admin)
			db.session.commit()
			click.echo(f"Admin user '{username}' ({email}) created successfully.")

	@app.cli.command("reset-admin-password")
	def reset_admin_password():
		if not Config.DATABASE_CONFIGURED:
			click.echo("Database is not configured.")
			return

		email = Config.ADMIN_EMAIL
		password = Config.ADMIN_PASSWORD
		username = Config.ADMIN_USERNAME or "admin"

		if not password:
			click.echo("Error: ADMIN_PASSWORD must be configured in .env")
			return

		with app.app_context():
			user = db.session.execute(
				db.select(AdminUser).where((AdminUser.username == username) | (AdminUser.email == email))
			).scalar_one_or_none()
			if not user:
				if not email:
					click.echo("Error: ADMIN_EMAIL must be configured in .env to create a new admin.")
					return
				user = AdminUser(username=username, email=email, is_active=True)
				db.session.add(user)

			user.username = username
			if email:
				user.email = email
			user.is_active = True
			user.set_password(password)
			db.session.commit()
			click.echo(f"Admin password reset for '{user.username}'.")

	@app.cli.command("send-test-email")
	def send_test_email():
		ok, result = send_contact_email(
			"Admin Test",
			Config.CONTACT_RECEIVER_EMAIL or "test@example.com",
			"Test Resend Portfolio",
			"Ini adalah email test dari aplikasi portfolio Flask menggunakan Resend.",
		)
		if ok:
			click.echo(f"Email test terkirim. Resend ID: {result}")
		else:
			click.echo(f"Email test gagal: {result}")

	@app.cli.command("test-cloudinary-upload")
	def test_cloudinary_upload():
		if not Config.CLOUDINARY_CONFIGURED or not cloudinary_config or not cloudinary_upload:
			click.echo("Cloudinary belum dikonfigurasi lengkap.")
			return

		cloudinary_config(
			cloud_name=Config.CLOUDINARY_CLOUD_NAME,
			api_key=Config.CLOUDINARY_API_KEY,
			api_secret=Config.CLOUDINARY_API_SECRET,
		)
		result = cloudinary_upload(
			"https://res.cloudinary.com/demo/image/upload/getting-started/shoes.jpg",
			folder="portfolio/tests",
			public_id="codex-cloudinary-test",
			overwrite=True,
			resource_type="image",
		)
		click.echo(f"Cloudinary upload sukses. Public ID: {result.get('public_id')}")
		click.echo(f"Secure URL: {result.get('secure_url')}")

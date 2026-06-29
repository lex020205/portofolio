import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy.engine import URL


BASE_DIR = Path(__file__).resolve().parent
env_path = BASE_DIR / ".env"
load_dotenv(dotenv_path=env_path, override=True)


def _str_to_bool(value, default=False):
	if value is None:
		return default
	val = str(value).strip().lower()
	return val in ("1", "true", "yes", "on")


def _get_clean_env(key, default=None):
	"""Read an environment variable, stripping surrounding whitespace and quotes."""
	val = os.getenv(key)
	if val is None:
		return default
	return val.strip().strip("'\"")


class Config:
	"""Application configuration loaded from environment.

	All values are read via os.getenv/dotenv and cleaned of surrounding quotes/whitespace
	to ensure compatibility across different operating systems.
	"""

	SECRET_KEY = _get_clean_env("SECRET_KEY")
	FLASK_DEBUG = _str_to_bool(_get_clean_env("FLASK_DEBUG"), False)

	TIDB_HOST = _get_clean_env("TIDB_HOST")
	TIDB_PORT = int(_get_clean_env("TIDB_PORT")) if _get_clean_env("TIDB_PORT") else None
	TIDB_USER = _get_clean_env("TIDB_USER")
	TIDB_PASSWORD = _get_clean_env("TIDB_PASSWORD")
	TIDB_DB_NAME = _get_clean_env("TIDB_DB_NAME")
	CA_PATH = _get_clean_env("CA_PATH")

	CLOUDINARY_CLOUD_NAME = _get_clean_env("CLOUDINARY_CLOUD_NAME")
	CLOUDINARY_API_KEY = _get_clean_env("CLOUDINARY_API_KEY")
	CLOUDINARY_API_SECRET = _get_clean_env("CLOUDINARY_API_SECRET")

	RESEND_API_KEY = _get_clean_env("RESEND_API_KEY")
	RESEND_FROM_EMAIL = _get_clean_env("RESEND_FROM_EMAIL")
	CONTACT_RECEIVER_EMAIL = _get_clean_env("CONTACT_RECEIVER_EMAIL")

	ADMIN_USERNAME = _get_clean_env("ADMIN_USERNAME", "admin")
	ADMIN_EMAIL = _get_clean_env("ADMIN_EMAIL")
	ADMIN_PASSWORD = _get_clean_env("ADMIN_PASSWORD")

	MAX_IMAGE_SIZE_MB = int(_get_clean_env("MAX_IMAGE_SIZE_MB", "5"))
	MAX_CONTENT_LENGTH = MAX_IMAGE_SIZE_MB * 1024 * 1024

	SQLALCHEMY_TRACK_MODIFICATIONS = False

	
	DATABASE_CONFIGURED = bool(TIDB_HOST and TIDB_USER and TIDB_PASSWORD and TIDB_DB_NAME)
	CLOUDINARY_CONFIGURED = bool(CLOUDINARY_CLOUD_NAME and CLOUDINARY_API_KEY and CLOUDINARY_API_SECRET)
	RESEND_CONFIGURED = bool(RESEND_API_KEY and RESEND_FROM_EMAIL and CONTACT_RECEIVER_EMAIL)

	@classmethod
	def build_database_url(cls):
		"""Return a SQLAlchemy DB URL object or None if not configured.

		We use URL.create to construct the database URL object safely.
		This prevents issues with special characters in credentials (like '@' or ':').
		"""
		if not cls.DATABASE_CONFIGURED:
			return None

		return URL.create(
			drivername="mysql+pymysql",
			username=cls.TIDB_USER,
			password=cls.TIDB_PASSWORD,
			host=cls.TIDB_HOST,
			port=cls.TIDB_PORT or 4000,
			database=cls.TIDB_DB_NAME,
		)

	@classmethod
	def get_engine_options(cls):
		"""Return engine/connect options for SQLAlchemy."""
		opts = {"pool_pre_ping": True, "pool_recycle": 300}
		
		# If a CA path is provided, forward it as connect args for TLS
		if cls.CA_PATH:
			ca_path = os.path.expanduser(cls.CA_PATH)
			if not os.path.isabs(ca_path):
				# Resolve relative to the project root directory
				ca_path = os.path.join(str(BASE_DIR), ca_path)
			
			ca_path = os.path.abspath(ca_path)
			
			# Check if file exists, warn if missing but keep to fail gracefully
			if not os.path.exists(ca_path):
				print(f"Warning: CA file not found at {ca_path}")
				
			opts.setdefault("connect_args", {})
			opts["connect_args"]["ssl"] = {"ca": ca_path}
		return opts


__all__ = ["Config"]

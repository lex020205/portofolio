from datetime import datetime

from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

from Backend.extensions import db


def _now_utc():
	return datetime.utcnow()


class AdminUser(UserMixin, db.Model):
	__tablename__ = "admin_users"

	id = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
	username = db.Column(db.String(80), unique=True, nullable=False, index=True)
	email = db.Column(db.String(120), unique=True, nullable=False, index=True)
	password_hash = db.Column(db.String(255), nullable=False)
	is_active = db.Column(db.Boolean, nullable=False, default=True)
	created_at = db.Column(db.DateTime, nullable=False, default=_now_utc)
	updated_at = db.Column(
		db.DateTime, nullable=False, default=_now_utc, onupdate=_now_utc
	)

	def set_password(self, password: str) -> None:
		self.password_hash = generate_password_hash(password)

	def check_password(self, password: str) -> bool:
		return check_password_hash(self.password_hash or "", password)

	def __repr__(self) -> str:
		return f"<AdminUser username={self.username!s}>"


class Profile(db.Model):
	__tablename__ = "profiles"

	id = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
	name = db.Column(db.String(255))
	professional_title = db.Column(db.String(255))
	short_bio = db.Column(db.String(512))
	about = db.Column(db.Text)
	phone = db.Column(db.String(50))
	location = db.Column(db.String(255))
	instagram_username = db.Column(db.String(255))
	instagram_url = db.Column(db.String(512))
	github_username = db.Column(db.String(255))
	github_url = db.Column(db.String(512))
	linkedin_url = db.Column(db.String(512))
	tiktok_url = db.Column(db.String(512))
	cv_url = db.Column(db.String(1024))
	profile_image_url = db.Column(db.String(1024))
	profile_image_public_id = db.Column(db.String(512))
	created_at = db.Column(db.DateTime, nullable=False, default=_now_utc)
	updated_at = db.Column(
		db.DateTime, nullable=False, default=_now_utc, onupdate=_now_utc
	)

	def __repr__(self) -> str:
		return f"<Profile name={self.name!s}>"


class Skill(db.Model):
	__tablename__ = "skills"

	id = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
	name = db.Column(db.String(255), nullable=False)
	category = db.Column(db.String(255))
	level = db.Column(db.String(50))
	icon = db.Column(db.String(512))
	image_url = db.Column(db.String(1024))
	image_public_id = db.Column(db.String(512))
	description = db.Column(db.Text)
	display_order = db.Column(db.Integer, nullable=False, default=0, index=True)
	is_active = db.Column(db.Boolean, nullable=False, default=True)
	created_at = db.Column(db.DateTime, nullable=False, default=_now_utc)
	updated_at = db.Column(
		db.DateTime, nullable=False, default=_now_utc, onupdate=_now_utc
	)

	def __repr__(self) -> str:
		return f"<Skill name={self.name!s} level={self.level!s}>"


class Experience(db.Model):
	__tablename__ = "experiences"

	id = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
	role = db.Column(db.String(255), nullable=False)
	organization = db.Column(db.String(255))
	location = db.Column(db.String(255))
	start_date = db.Column(db.Date)
	end_date = db.Column(db.Date, nullable=True)
	is_current = db.Column(db.Boolean, nullable=False, default=False)
	description = db.Column(db.Text)
	image_url = db.Column(db.String(1024))
	image_public_id = db.Column(db.String(512))
	display_order = db.Column(db.Integer, nullable=False, default=0, index=True)
	is_active = db.Column(db.Boolean, nullable=False, default=True)
	created_at = db.Column(db.DateTime, nullable=False, default=_now_utc)
	updated_at = db.Column(
		db.DateTime, nullable=False, default=_now_utc, onupdate=_now_utc
	)

	def __repr__(self) -> str:
		return f"<Experience role={self.role!s} at={self.organization!s}>"


class Project(db.Model):
	__tablename__ = "projects"

	id = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
	title = db.Column(db.String(255), nullable=False)
	slug = db.Column(db.String(255), nullable=False, unique=True, index=True)
	short_description = db.Column(db.String(512))
	full_description = db.Column(db.Text)
	technologies = db.Column(db.String(512))
	role = db.Column(db.String(255))
	github_url = db.Column(db.String(1024))
	live_url = db.Column(db.String(1024))
	image_url = db.Column(db.String(1024))
	image_public_id = db.Column(db.String(512))
	is_featured = db.Column(db.Boolean, nullable=False, default=False)
	is_published = db.Column(db.Boolean, nullable=False, default=False, index=True)
	display_order = db.Column(db.Integer, nullable=False, default=0, index=True)
	created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=_now_utc)
	updated_at = db.Column(
		db.DateTime(timezone=True), nullable=False, default=_now_utc, onupdate=_now_utc
	)

	def __repr__(self) -> str:
		return f"<Project title={self.title!s} slug={self.slug!s}>"


class ContactMessage(db.Model):
	__tablename__ = "contact_messages"

	id = db.Column(db.BigInteger, primary_key=True, autoincrement=True)
	name = db.Column(db.String(255), nullable=False)
	email = db.Column(db.String(255), nullable=False)
	subject = db.Column(db.String(255))
	message = db.Column(db.Text, nullable=False)
	status = db.Column(db.String(50), nullable=False, default="new", index=True)
	email_sent = db.Column(db.Boolean, nullable=False, default=False)
	email_error = db.Column(db.Text, nullable=True)
	created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=_now_utc)
	updated_at = db.Column(
		db.DateTime(timezone=True), nullable=False, default=_now_utc, onupdate=_now_utc
	)

	def __repr__(self) -> str:
		return f"<ContactMessage from={self.email!s} status={self.status!s}>"


__all__ = [
	"db",
	"AdminUser",
	"Profile",
	"Skill",
	"Experience",
	"Project",
	"ContactMessage",
]

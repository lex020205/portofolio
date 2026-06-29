import re
from urllib.parse import urlparse

from flask_wtf import FlaskForm
from flask_wtf.file import FileAllowed, FileField
from wtforms import StringField, TextAreaField, IntegerField, BooleanField, DateField, SelectField
from wtforms.validators import DataRequired, Optional, Length, Email, ValidationError


def normalize_url(value):
    if not value:
        return value
    value = value.strip()
    if not value:
        return value
    if not re.match(r"^https?://", value, re.I):
        value = f"https://{value.lstrip('/')}"
    return value


class FlexibleURL:
    """Accept profile/social URLs with or without https://."""

    def __init__(self, message=None):
        self.message = message or "URL tidak valid. Contoh: https://linkedin.com/in/nama-anda"

    def __call__(self, form, field):
        if not field.data:
            return
        normalized = normalize_url(field.data)
        parsed = urlparse(normalized)
        if parsed.scheme not in ("http", "https") or not parsed.netloc or "." not in parsed.netloc:
            raise ValidationError(self.message)
        field.data = normalized


class ContactForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(), Length(max=255)])
    email = StringField("Email", validators=[DataRequired(), Email(), Length(max=255)])
    subject = StringField("Subject", validators=[Optional(), Length(max=255)])
    message = TextAreaField("Message", validators=[DataRequired(), Length(max=2000)])


class ProfileForm(FlaskForm):
    name = StringField("Name", validators=[Optional(), Length(max=255)])
    professional_title = StringField("Professional Title", validators=[Optional(), Length(max=255)])
    short_bio = StringField("Short Bio", validators=[Optional(), Length(max=512)])
    about = TextAreaField("About", validators=[Optional()])
    phone = StringField("Phone", validators=[Optional(), Length(max=50)])
    location = StringField("Location", validators=[Optional(), Length(max=255)])
    instagram_url = StringField("Instagram URL", validators=[Optional(), FlexibleURL(), Length(max=512)])
    github_url = StringField("GitHub URL", validators=[Optional(), FlexibleURL(), Length(max=512)])
    linkedin_url = StringField("LinkedIn URL", validators=[Optional(), FlexibleURL(), Length(max=512)])
    tiktok_url = StringField("TikTok URL", validators=[Optional(), FlexibleURL(), Length(max=512)])
    cv_url = StringField("CV URL", validators=[Optional(), FlexibleURL(), Length(max=1024)])
    cv_file = FileField(
        "Upload CV (JPG)",
        validators=[Optional(), FileAllowed(["jpg", "jpeg"], "Gunakan file JPG.")],
    )
    profile_image_url = StringField("Profile Image URL", validators=[Optional(), FlexibleURL(), Length(max=1024)])
    profile_image_file = FileField(
        "Upload Foto Profile",
        validators=[Optional(), FileAllowed(["jpg", "jpeg", "png", "webp", "gif"], "Gunakan file gambar.")],
    )


class SkillForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(), Length(max=255)])
    category = StringField("Category", validators=[Optional(), Length(max=255)])
    level = StringField("Level", validators=[Optional(), Length(max=50)])
    icon = StringField("Icon", validators=[Optional(), Length(max=512)])
    image_url = StringField("Image URL", validators=[Optional(), FlexibleURL(), Length(max=1024)])
    image_file = FileField(
        "Upload Foto/Icon",
        validators=[Optional(), FileAllowed(["jpg", "jpeg", "png", "webp", "gif", "svg"], "Gunakan file gambar.")],
    )
    description = TextAreaField("Description", validators=[Optional()])
    display_order = IntegerField("Display Order", validators=[Optional()])
    is_active = BooleanField("Is Active")


class ExperienceForm(FlaskForm):
    role = StringField("Role", validators=[DataRequired(), Length(max=255)])
    organization = StringField("Organization", validators=[Optional(), Length(max=255)])
    location = StringField("Location", validators=[Optional(), Length(max=255)])
    start_date = DateField("Start Date", validators=[Optional()])
    end_date = DateField("End Date", validators=[Optional()])
    is_current = BooleanField("Is Current")
    description = TextAreaField("Description", validators=[Optional()])
    image_url = StringField("Image URL", validators=[Optional(), FlexibleURL(), Length(max=1024)])
    image_file = FileField(
        "Upload Foto",
        validators=[Optional(), FileAllowed(["jpg", "jpeg", "png", "webp", "gif"], "Gunakan file gambar.")],
    )
    display_order = IntegerField("Display Order", validators=[Optional()])
    is_active = BooleanField("Is Active")


class ProjectForm(FlaskForm):
    title = StringField("Title", validators=[DataRequired(), Length(max=255)])
    slug = StringField("Slug", validators=[DataRequired(), Length(max=255)])
    short_description = StringField("Short Description", validators=[Optional(), Length(max=512)])
    full_description = TextAreaField("Full Description", validators=[Optional()])
    technologies = StringField("Technologies", validators=[Optional(), Length(max=512)])
    role = StringField("Role", validators=[Optional(), Length(max=255)])
    github_url = StringField("GitHub URL", validators=[Optional(), FlexibleURL(), Length(max=1024)])
    live_url = StringField("Live URL", validators=[Optional(), FlexibleURL(), Length(max=1024)])
    image_url = StringField("Image URL", validators=[Optional(), FlexibleURL(), Length(max=1024)])
    image_file = FileField(
        "Upload Foto Project",
        validators=[Optional(), FileAllowed(["jpg", "jpeg", "png", "webp", "gif"], "Gunakan file gambar.")],
    )
    is_featured = BooleanField("Is Featured")
    is_published = BooleanField("Is Published")
    display_order = IntegerField("Display Order", validators=[Optional()])

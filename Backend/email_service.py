from html import escape

import resend

from config import Config


def send_contact_email(name, email, subject, message):
	if not Config.RESEND_CONFIGURED:
		return False, "Resend belum dikonfigurasi lengkap di .env."

	resend.api_key = Config.RESEND_API_KEY

	safe_name = escape(name or "-")
	safe_email = escape(email or "-")
	safe_subject = escape(subject or "Pesan dari portfolio")
	safe_message = escape(message or "").replace("\n", "<br>")

	try:
		response = resend.Emails.send(
			{
				"from": Config.RESEND_FROM_EMAIL,
				"to": [Config.CONTACT_RECEIVER_EMAIL],
				"reply_to": email,
				"subject": f"Portfolio Contact: {subject or 'Pesan Baru'}",
				"html": f"""
					<h2>Pesan Baru dari Portfolio</h2>
					<p><strong>Nama:</strong> {safe_name}</p>
					<p><strong>Email:</strong> {safe_email}</p>
					<p><strong>Subject:</strong> {safe_subject}</p>
					<hr>
					<p>{safe_message}</p>
				""",
			}
		)
		return True, response.get("id", "sent")
	except Exception as exc:
		return False, str(exc)

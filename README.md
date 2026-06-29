# Tugas_Portofolio

Portfolio Flask app with a modular blueprint structure.

## Structure

- `Backend/utama/utama.py` handles the public site routes.
- `Backend/admin/` contains the admin blueprints: dashboard, login, profiles, skills, experience, projects, messages, and upload.
- `Frontend/utama/` contains the public templates, CSS, and JS.
- `Frontend/admin/` contains the admin templates, CSS, and JS.
- `app.py` is the application factory and bootstrap entrypoint.

## Run

Use these commands after TiDB credentials are available in `.env`:

```
flask --app app:create_app check-config
flask --app app:create_app init-db
flask --app app:create_app create-admin
flask --app app:create_app run --debug
```

`check-config` prints whether the database, Cloudinary, and Resend are configured.
`init-db` runs `db.create_all()` when TiDB is configured.
`create-admin` creates the initial admin user from `.env` credentials.

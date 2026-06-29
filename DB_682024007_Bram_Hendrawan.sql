-- File ini adalah dokumentasi skema untuk TiDB / MySQL.
-- Tabel aplikasi dapat dibuat menggunakan:
--   flask --app app:create_app init-db
--
-- Tipe dan constraint disesuaikan agar kompatibel dengan TiDB/MySQL.

CREATE TABLE IF NOT EXISTS admin_users (
	id BIGINT AUTO_INCREMENT PRIMARY KEY,
	username VARCHAR(80) NOT NULL,
	email VARCHAR(120) NOT NULL,
	password_hash VARCHAR(255) NOT NULL,
	is_active BOOLEAN NOT NULL DEFAULT TRUE,
	created_at DATETIME(6) NOT NULL,
	updated_at DATETIME(6) NOT NULL,
	UNIQUE KEY uq_admin_username (username),
	UNIQUE KEY uq_admin_email (email)
);

CREATE TABLE IF NOT EXISTS profiles (
	id BIGINT AUTO_INCREMENT PRIMARY KEY,
	name VARCHAR(255),
	professional_title VARCHAR(255),
	short_bio VARCHAR(512),
	about TEXT,
	phone VARCHAR(50),
	location VARCHAR(255),
	instagram_username VARCHAR(255),
	instagram_url VARCHAR(512),
	github_username VARCHAR(255),
	github_url VARCHAR(512),
	linkedin_url VARCHAR(512),
	tiktok_url VARCHAR(512),
	cv_url VARCHAR(1024),
	profile_image_url VARCHAR(1024),
	profile_image_public_id VARCHAR(512),
	created_at DATETIME(6) NOT NULL,
	updated_at DATETIME(6) NOT NULL
);

CREATE TABLE IF NOT EXISTS skills (
	id BIGINT AUTO_INCREMENT PRIMARY KEY,
	name VARCHAR(255) NOT NULL,
	category VARCHAR(255),
	level VARCHAR(50),
	icon VARCHAR(512),
	image_url VARCHAR(1024),
	image_public_id VARCHAR(512),
	description TEXT,
	display_order INT NOT NULL DEFAULT 0,
	is_active BOOLEAN NOT NULL DEFAULT TRUE,
	created_at DATETIME(6) NOT NULL,
	updated_at DATETIME(6) NOT NULL,
	INDEX idx_skills_display_order (display_order)
);

CREATE TABLE IF NOT EXISTS experiences (
	id BIGINT AUTO_INCREMENT PRIMARY KEY,
	role VARCHAR(255) NOT NULL,
	organization VARCHAR(255),
	location VARCHAR(255),
	start_date DATE,
	end_date DATE,
	is_current BOOLEAN NOT NULL DEFAULT FALSE,
	description TEXT,
	image_url VARCHAR(1024),
	image_public_id VARCHAR(512),
	display_order INT NOT NULL DEFAULT 0,
	is_active BOOLEAN NOT NULL DEFAULT TRUE,
	created_at DATETIME(6) NOT NULL,
	updated_at DATETIME(6) NOT NULL,
	INDEX idx_experiences_display_order (display_order)
);

CREATE TABLE IF NOT EXISTS projects (
	id BIGINT AUTO_INCREMENT PRIMARY KEY,
	title VARCHAR(255) NOT NULL,
	slug VARCHAR(255) NOT NULL,
	short_description VARCHAR(512),
	full_description TEXT,
	technologies VARCHAR(512),
	role VARCHAR(255),
	github_url VARCHAR(1024),
	live_url VARCHAR(1024),
	image_url VARCHAR(1024),
	image_public_id VARCHAR(512),
	is_featured BOOLEAN NOT NULL DEFAULT FALSE,
	is_published BOOLEAN NOT NULL DEFAULT FALSE,
	display_order INT NOT NULL DEFAULT 0,
	created_at DATETIME(6) NOT NULL,
	updated_at DATETIME(6) NOT NULL,
	UNIQUE KEY uq_projects_slug (slug),
	INDEX idx_projects_published (is_published),
	INDEX idx_projects_display_order (display_order)
);

CREATE TABLE IF NOT EXISTS contact_messages (
	id BIGINT AUTO_INCREMENT PRIMARY KEY,
	name VARCHAR(255) NOT NULL,
	email VARCHAR(255) NOT NULL,
	subject VARCHAR(255),
	message TEXT NOT NULL,
	status VARCHAR(50) NOT NULL DEFAULT 'new',
	email_sent BOOLEAN NOT NULL DEFAULT FALSE,
	email_error TEXT,
	created_at DATETIME(6) NOT NULL,
	updated_at DATETIME(6) NOT NULL,
	INDEX idx_contact_status (status)
);



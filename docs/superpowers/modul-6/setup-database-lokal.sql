CREATE DATABASE IF NOT EXISTS appcenter_pkpl CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE appcenter_pkpl;

SET FOREIGN_KEY_CHECKS=0;

CREATE TABLE IF NOT EXISTS `admin` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `username` LONGTEXT NOT NULL,
  `password` LONGTEXT NOT NULL,
  `up_link` LONGTEXT NOT NULL,
  `ip` LONGTEXT NOT NULL,
  `role` VARCHAR(100),
  `pin` VARCHAR(10),
  `email` VARCHAR(255),
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `affiliate_member` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `created` INTEGER NOT NULL,
  `email` VARCHAR(255) NOT NULL,
  `unix` VARCHAR(255) NOT NULL,
  `kupon` VARCHAR(255),
  `kupon_decrease_value` INTEGER NOT NULL,
  `kupon_income_idr` INTEGER NOT NULL,
  `payout_bank_name` VARCHAR(255),
  `payout_no_rek` VARCHAR(255),
  `payout_name` VARCHAR(255),
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `affiliate_payouts` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `created` INTEGER NOT NULL,
  `affiliate_email` VARCHAR(255) NOT NULL,
  `accepted_by` VARCHAR(255) NOT NULL,
  `note` VARCHAR(255) NOT NULL,
  `amount` INTEGER NOT NULL,
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `affiliate_transaksi` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `product_name` VARCHAR(255) NOT NULL,
  `created_at` INTEGER NOT NULL,
  `affiliate_income` INTEGER NOT NULL,
  `tanggal` INTEGER NOT NULL,
  `bulan` INTEGER NOT NULL,
  `tahun` INTEGER NOT NULL,
  `invoice_code` VARCHAR(255) NOT NULL,
  `already_paid` INTEGER NOT NULL,
  `paid_at` INTEGER,
  `affiliator_email` VARCHAR(255) NOT NULL,
  `customer_email` VARCHAR(255) NOT NULL,
  `customer_name` VARCHAR(255) NOT NULL,
  `customer_paid_price` INTEGER NOT NULL,
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `app_admin_session` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `username` LONGTEXT NOT NULL,
  `session` LONGTEXT NOT NULL,
  `created` INTEGER NOT NULL,
  `ip` VARCHAR(255) NOT NULL,
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `customized_token` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `expired` INTEGER NOT NULL,
  `token` VARCHAR(255) NOT NULL,
  `machine_id` VARCHAR(255),
  `product` VARCHAR(255) NOT NULL,
  `created` INTEGER,
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `device` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `order_id` INTEGER NOT NULL,
  `email` LONGTEXT NOT NULL,
  `expired` INTEGER NOT NULL,
  `product` LONGTEXT NOT NULL,
  `machine_id` LONGTEXT NOT NULL,
  `created` INTEGER NOT NULL,
  `duration` INTEGER NOT NULL,
  `label` VARCHAR(255) NOT NULL,
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `device_online_status` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `user` TEXT NOT NULL,
  `last_ping` INTEGER NOT NULL,
  `machine_id` VARCHAR(255) NOT NULL,
  `is_trial` INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `file` (
  `id` VARCHAR(75) NOT NULL,
  `name` LONGTEXT NOT NULL,
  `extension` LONGTEXT NOT NULL,
  `size` LONGTEXT NOT NULL,
  `is_setup` INTEGER NOT NULL,
  `created` INTEGER NOT NULL,
  `uploaded_by` VARCHAR(255) NOT NULL,
  `product_id` INTEGER NOT NULL,
  `public` INTEGER NOT NULL,
  `alias` LONGTEXT NOT NULL,
  `downloaded` INTEGER NOT NULL,
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `invoice` (
  `id` VARCHAR(255) NOT NULL,
  `data` LONGTEXT NOT NULL,
  `email` LONGTEXT NOT NULL,
  `created` INTEGER,
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `labs_membership_session` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `email` VARCHAR(255) NOT NULL,
  `session` VARCHAR(255) NOT NULL,
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `live_chat_attachment` (
  `id` VARCHAR(255) NOT NULL,
  `name` VARCHAR(255),
  `size` BIGINT,
  `message_id` VARCHAR(255),
  `sender_id` VARCHAR(255),
  `file_id` VARCHAR(255),
  `type` VARCHAR(255),
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `live_chat_message` (
  `id` VARCHAR(255) NOT NULL,
  `seen_by_ids` LONGTEXT,
  `message` LONGTEXT,
  `sender_id` VARCHAR(255),
  `sent` BIGINT,
  `attachment_ids` LONGTEXT,
  `ip` VARCHAR(100),
  `is_public` INTEGER,
  `machine_id` VARCHAR(255),
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `live_chat_user` (
  `id` VARCHAR(255) NOT NULL,
  `name` VARCHAR(255),
  `email` VARCHAR(255),
  `since` BIGINT,
  `role` VARCHAR(100),
  `special_role` INTEGER,
  `banned` INTEGER,
  `avatar` TEXT,
  `ip` VARCHAR(100),
  `updated_name` INTEGER,
  `updated` BIGINT,
  `online` INTEGER,
  `machine_id` VARCHAR(100),
  `currently_opening_chat` INTEGER,
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `monitoring_accounts` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `new_order_count` INTEGER NOT NULL,
  `new_order_potensi` INTEGER NOT NULL,
  `ready_for_send` INTEGER NOT NULL,
  `ready_for_send_potensi` INTEGER NOT NULL,
  `order_complain` INTEGER NOT NULL,
  `order_cancelation` INTEGER NOT NULL,
  `chat_unread` INTEGER NOT NULL,
  `discuss` INTEGER NOT NULL,
  `review` INTEGER NOT NULL,
  `product_seen` INTEGER NOT NULL,
  `balance` INTEGER NOT NULL,
  `reputation_level` INTEGER NOT NULL,
  `reputation_score` INTEGER NOT NULL,
  `order_deadline` INTEGER NOT NULL,
  `order_total_balance` INTEGER NOT NULL,
  `order_deadline_background_color` INTEGER NOT NULL,
  `shop_avatar` VARCHAR(255) NOT NULL,
  `shop_badge` VARCHAR(255) NOT NULL,
  `siap_dikirim_date` INTEGER NOT NULL,
  `last_updated` INTEGER NOT NULL,
  `product_count` INTEGER NOT NULL,
  `cookies` LONGTEXT NOT NULL,
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `monitoring_cookies` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `cookies` LONGTEXT NOT NULL,
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `news` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `created` INTEGER NOT NULL,
  `message` TEXT NOT NULL,
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `online_devices` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `product_name` VARCHAR(255) NOT NULL,
  `last_online_epoch` INTEGER,
  `last_online_date` INTEGER,
  `last_online_month` INTEGER,
  `last_online_year` INTEGER,
  `machine_id` VARCHAR(255),
  `customer_name` VARCHAR(255) NOT NULL,
  `customer_email` VARCHAR(255) NOT NULL,
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `order_list` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `items` LONGTEXT NOT NULL,
  `created` INTEGER NOT NULL,
  `confirmed_by` LONGTEXT NOT NULL,
  `status` LONGTEXT NOT NULL,
  `payment` LONGTEXT NOT NULL,
  `status_badge` LONGTEXT NOT NULL,
  `last_updated` VARCHAR(50) NOT NULL DEFAULT "",
  `note` LONGTEXT NOT NULL,
  `user` LONGTEXT NOT NULL,
  `duration` INTEGER NOT NULL,
  `voucer` LONGTEXT NOT NULL,
  `payment_request_id` VARCHAR(100),
  `payment_id` VARCHAR(100),
  `channel_code` VARCHAR(50),
  `total_amount` INTEGER,
  `admin_fee` INTEGER DEFAULT 0,
  `payment_url` TEXT,
  `va_number` VARCHAR(50),
  `qr_string` TEXT,
  `payment_expires_at` INTEGER,
  `paid_at` INTEGER,
  `invoice_token` VARCHAR(64),
  PRIMARY KEY (`id`),
  UNIQUE INDEX `order_list_invoice_token_key` (`invoice_token`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `payment_settings` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `gateway_name` VARCHAR(50) NOT NULL,
  `api_key` VARCHAR(255),
  `project_name` VARCHAR(255),
  `callback_url` VARCHAR(500),
  `webhook_secret` VARCHAR(255),
  `is_active` BOOLEAN NOT NULL DEFAULT 1,
  `expiry_minutes` INTEGER NOT NULL DEFAULT 1440,
  `admin_fee` INTEGER NOT NULL DEFAULT 0,
  `admin_fee_percent` DOUBLE NOT NULL DEFAULT 0,
  `updated_at` DATETIME(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3),
  PRIMARY KEY (`id`),
  UNIQUE INDEX `payment_settings_gateway_name_key` (`gateway_name`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `categories` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `name` VARCHAR(191) NOT NULL,
  `slug` VARCHAR(191) NOT NULL,
  `icon` LONGTEXT,
  `description` LONGTEXT,
  `is_active` BOOLEAN NOT NULL DEFAULT 1,
  `created_at` INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY (`id`),
  UNIQUE INDEX `categories_slug_key` (`slug`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `products` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `name` LONGTEXT NOT NULL,
  `image` LONGTEXT NOT NULL,
  `product_id` INTEGER NOT NULL,
  `description` LONGTEXT NOT NULL,
  `price` FLOAT NOT NULL,
  `is_discount` BOOLEAN NOT NULL,
  `discount_percent` INTEGER NOT NULL,
  `is_active` BOOLEAN NOT NULL DEFAULT 1,
  `tutorials` LONGTEXT,
  `installer_files` LONGTEXT,
  `category_id` INTEGER,
  `category_ids` LONGTEXT,
  `is_bundle` BOOLEAN NOT NULL DEFAULT 0,
  `bundle_items` LONGTEXT,
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `refund_session` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `email` VARCHAR(255),
  `session` VARCHAR(255),
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `reset_password` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `name` LONGTEXT NOT NULL,
  `email` LONGTEXT NOT NULL,
  `is_taked` BOOLEAN NOT NULL,
  `created` INTEGER NOT NULL,
  `expired` INTEGER NOT NULL,
  `token` VARCHAR(100) NOT NULL,
  `user_id` INTEGER,
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `token_device_activation` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `token` LONGTEXT NOT NULL,
  `created` INTEGER NOT NULL,
  `order_id` INTEGER NOT NULL,
  `duration` INTEGER NOT NULL,
  `product` TINYTEXT NOT NULL,
  `taked` INTEGER,
  `taked_at` INTEGER,
  `taked_ip` LONGTEXT,
  `user` LONGTEXT,
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `trial` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `user` VARCHAR(255) NOT NULL,
  `machine_id` TEXT NOT NULL,
  `created` INTEGER NOT NULL,
  `expired` INTEGER NOT NULL,
  `product` VARCHAR(255) NOT NULL,
  `token` VARCHAR(255) NOT NULL,
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `update_files` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `zip_file` VARCHAR(255) NOT NULL,
  `file_name` VARCHAR(255) NOT NULL,
  `uploaded` INTEGER NOT NULL,
  `product_name` VARCHAR(255) NOT NULL,
  `build_number` INTEGER,
  `build_version_str` VARCHAR(25) NOT NULL,
  `notes` TEXT NOT NULL,
  `size` INTEGER,
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `user` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `original_id` INTEGER NOT NULL,
  `email` LONGTEXT NOT NULL,
  `password` LONGTEXT NOT NULL,
  `verified` BOOLEAN NOT NULL,
  `banned` BOOLEAN NOT NULL,
  `created` INTEGER NOT NULL,
  `ip` LONGTEXT NOT NULL,
  `name` LONGTEXT NOT NULL,
  `avatar` VARCHAR(255) NOT NULL,
  `whatsapp` LONGTEXT NOT NULL,
  `company` LONGTEXT NOT NULL,
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `user_location` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `ip` VARCHAR(100),
  `user_id` INTEGER,
  `user_email` VARCHAR(100),
  `user_name` VARCHAR(100),
  `user_verified` VARCHAR(100),
  `user_since` INTEGER,
  `country` VARCHAR(100),
  `region` VARCHAR(100),
  `timezone` VARCHAR(100),
  `city` VARCHAR(100),
  `latitude` FLOAT,
  `longtitude` FLOAT,
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `verification_token` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `name` LONGTEXT NOT NULL,
  `email` LONGTEXT NOT NULL,
  `token` VARCHAR(244) NOT NULL,
  `is_taked` BOOLEAN NOT NULL,
  `created` INTEGER NOT NULL,
  `expired` INTEGER NOT NULL,
  `user_id` INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `smtp_settings` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `host` VARCHAR(255) NOT NULL,
  `port` INTEGER NOT NULL DEFAULT 587,
  `secure` BOOLEAN NOT NULL DEFAULT 0,
  `encryption` VARCHAR(20) NOT NULL DEFAULT "tls",
  `username` VARCHAR(255) NOT NULL,
  `password` VARCHAR(500) NOT NULL,
  `from_email` VARCHAR(255) NOT NULL,
  `from_name` VARCHAR(255) NOT NULL DEFAULT "AppCenter",
  `reply_to` VARCHAR(255),
  `is_active` BOOLEAN NOT NULL DEFAULT 1,
  `require_auth` BOOLEAN NOT NULL DEFAULT 1,
  `updated_at` DATETIME(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3),
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `visitor_message_limit` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `ip` VARCHAR(255) NOT NULL,
  `created` INTEGER NOT NULL,
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `voucers` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `use_limit_claim` BOOLEAN NOT NULL,
  `limit_claim` INTEGER NOT NULL,
  `code` LONGTEXT NOT NULL,
  `claimed` INTEGER NOT NULL,
  `created` INTEGER NOT NULL,
  `created_by` LONGTEXT NOT NULL,
  `voucer_type` VARCHAR(255) NOT NULL,
  `decrease_value` INTEGER NOT NULL,
  `products` TEXT NOT NULL,
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `database_backups` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `filename` VARCHAR(255) NOT NULL,
  `file_path` TEXT NOT NULL,
  `file_size` BIGINT NOT NULL DEFAULT 0,
  `checksum_sha256` VARCHAR(64),
  `table_count` INTEGER NOT NULL DEFAULT 0,
  `record_count` INTEGER NOT NULL DEFAULT 0,
  `status` VARCHAR(50) NOT NULL,
  `progress` INTEGER NOT NULL DEFAULT 0,
  `current_step` VARCHAR(255),
  `error_message` TEXT,
  `created_by` VARCHAR(255) NOT NULL,
  `created_at` INTEGER NOT NULL,
  `completed_at` INTEGER,
  `download_count` INTEGER NOT NULL DEFAULT 0,
  `last_download_at` INTEGER,
  `last_download_by` VARCHAR(255),
  `last_download_ip` VARCHAR(100),
  `last_download_ua` TEXT,
  `last_download_browser` VARCHAR(150),
  `download_history` LONGTEXT,
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `device_hwid_history` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `token_id` INTEGER,
  `order_id` INTEGER,
  `user_email` VARCHAR(255) NOT NULL,
  `product` VARCHAR(255) NOT NULL,
  `old_hwid` TEXT NOT NULL,
  `new_hwid` TEXT NOT NULL,
  `created_at` INTEGER NOT NULL,
  `ip` VARCHAR(100) NOT NULL,
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `sessions` (
  `session_id` VARCHAR(128) NOT NULL,
  `expires` INTEGER UNSIGNED NOT NULL,
  `data` MEDIUMTEXT,
  PRIMARY KEY (`session_id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `oauth_clients` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `client_id` VARCHAR(64) NOT NULL,
  `client_secret_hash` VARCHAR(255),
  `name` VARCHAR(255) NOT NULL,
  `description` TEXT,
  `icon_url` TEXT,
  `allowed_redirect_uris` TEXT NOT NULL,
  `allowed_origins` TEXT,
  `allowed_scopes` VARCHAR(255) NOT NULL DEFAULT "profile email",
  `is_trusted` BOOLEAN NOT NULL DEFAULT 0,
  `is_active` BOOLEAN NOT NULL DEFAULT 1,
  `created_by` VARCHAR(100),
  `created_at` DATETIME(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3),
  `updated_at` DATETIME(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3),
  PRIMARY KEY (`id`),
  UNIQUE INDEX `oauth_clients_client_id_key` (`client_id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `oauth_auth_codes` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `code` VARCHAR(128) NOT NULL,
  `client_id` VARCHAR(64) NOT NULL,
  `user_id` INTEGER NOT NULL,
  `redirect_uri` TEXT NOT NULL,
  `scopes` VARCHAR(255) NOT NULL,
  `code_challenge` VARCHAR(128),
  `code_challenge_method` VARCHAR(10),
  `expires_at` DATETIME(3) NOT NULL,
  `is_used` BOOLEAN NOT NULL DEFAULT 0,
  `created_at` DATETIME(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3),
  PRIMARY KEY (`id`),
  UNIQUE INDEX `oauth_auth_codes_code_key` (`code`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `oauth_access_tokens` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `token` VARCHAR(128) NOT NULL,
  `refresh_token` VARCHAR(128),
  `client_id` VARCHAR(64) NOT NULL,
  `user_id` INTEGER NOT NULL,
  `scopes` VARCHAR(255) NOT NULL,
  `expires_at` DATETIME(3) NOT NULL,
  `refresh_expires_at` DATETIME(3),
  `revoked` BOOLEAN NOT NULL DEFAULT 0,
  `ip` VARCHAR(100),
  `user_agent` TEXT,
  `created_at` DATETIME(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3),
  `last_used_at` DATETIME(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3),
  PRIMARY KEY (`id`),
  UNIQUE INDEX `oauth_access_tokens_token_key` (`token`),
  UNIQUE INDEX `oauth_access_tokens_refresh_token_key` (`refresh_token`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS `oauth_user_consents` (
  `id` INTEGER NOT NULL AUTO_INCREMENT,
  `user_id` INTEGER NOT NULL,
  `client_id` VARCHAR(64) NOT NULL,
  `scopes` VARCHAR(255) NOT NULL,
  `granted_at` DATETIME(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3),
  `updated_at` DATETIME(3) NOT NULL DEFAULT CURRENT_TIMESTAMP(3),
  PRIMARY KEY (`id`)
) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

SET FOREIGN_KEY_CHECKS=1;
USE appcenter_pkpl;
INSERT INTO admin (username,password,up_link,ip,role,pin,email) VALUES ('<username admin demo lokal>','<password demo lokal>','','127.0.0.1','admin','<PIN demo lokal>','admin.demo@appcenter.local');
INSERT INTO user (original_id,email,password,verified,banned,created,ip,name,avatar,whatsapp,company) VALUES (1,'<email demo lokal>','<password demo lokal>',1,0,UNIX_TIMESTAMP(),'127.0.0.1','Member Demo','','','');
INSERT INTO categories (name,slug,icon,description,is_active,created_at) VALUES ('Software','software',NULL,'Kategori demo lokal',1,UNIX_TIMESTAMP());
INSERT INTO products (name,image,product_id,description,price,is_discount,discount_percent,is_active,category_id,is_bundle) VALUES
('Produk Demo 1','',1,'Produk demo untuk pengujian lokal Modul 6',50000,0,0,1,1,0),
('Produk Demo 2','',2,'Produk demo kedua untuk katalog lokal',75000,1,10,1,1,0),
('Produk Demo Gratis','',3,'Produk demo gratis untuk katalog lokal',0,0,0,1,1,0);
SELECT (SELECT COUNT(*) FROM information_schema.tables WHERE table_schema='appcenter_pkpl') AS jumlah_tabel,
(SELECT COUNT(*) FROM user) AS jumlah_user,(SELECT COUNT(*) FROM admin) AS jumlah_admin,(SELECT COUNT(*) FROM products) AS jumlah_produk;

-- Catatan versi superpowers: kredensial demo lokal disamarkan; aslinya ada di file lokal Mac fiko.

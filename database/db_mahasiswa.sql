-- Import lewat phpMyAdmin: tab "Import" -> pilih file ini -> Go
CREATE DATABASE IF NOT EXISTS db_mahasiswa CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
USE db_mahasiswa;

CREATE TABLE IF NOT EXISTS mahasiswa (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nim VARCHAR(20) NOT NULL UNIQUE,
  nama VARCHAR(100) NOT NULL,
  jurusan VARCHAR(100) NOT NULL,
  ipk DECIMAL(3,2) NOT NULL DEFAULT 0.00,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

INSERT IGNORE INTO mahasiswa (nim, nama, jurusan, ipk) VALUES
('2024001', 'Budi Santoso', 'Teknik Informatika', 3.50),
('2024002', 'Siti Aminah', 'Sistem Informasi', 3.75);

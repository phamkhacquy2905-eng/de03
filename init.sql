SET NAMES utf8mb4;

CREATE DATABASE IF NOT EXISTS de03_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE de03_db;

CREATE TABLE IF NOT EXISTS `user` (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

INSERT INTO `user` (name) VALUES
('Phạm Khắc Quy - DH52301662'),
('Nguyễn Văn A'),
('Trần Thị B');
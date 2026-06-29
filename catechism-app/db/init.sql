CREATE DATABASE IF NOT EXISTS catechism DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE catechism;

-- Users
CREATE TABLE IF NOT EXISTS users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  email VARCHAR(120) NOT NULL UNIQUE,
  password_hash VARCHAR(256) NOT NULL,
  display_name VARCHAR(120),
  is_admin TINYINT DEFAULT 0,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Lessons / CCC content
CREATE TABLE IF NOT EXISTS lessons (
  id INT AUTO_INCREMENT PRIMARY KEY,
  title VARCHAR(255) NOT NULL,
  slug VARCHAR(255),
  content TEXT,
  source VARCHAR(64),
  source_ref VARCHAR(64),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- CCC paragraphs (numbered 1..2865)
CREATE TABLE IF NOT EXISTS ccc_paragraphs (
  id INT AUTO_INCREMENT PRIMARY KEY,
  para_number INT NOT NULL UNIQUE,
  text_vi TEXT,
  text_en TEXT
);

-- Bible structure
CREATE TABLE IF NOT EXISTS bible_books (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name_vi VARCHAR(120) NOT NULL,
  name_en VARCHAR(120) NOT NULL,
  testament ENUM('OT','NT') NOT NULL,
  book_order INT
);

CREATE TABLE IF NOT EXISTS bible_verses (
  id INT AUTO_INCREMENT PRIMARY KEY,
  book_id INT NOT NULL,
  chapter INT NOT NULL,
  verse INT NOT NULL,
  text_vi TEXT,
  text_en TEXT,
  FOREIGN KEY (book_id) REFERENCES bible_books(id) ON DELETE CASCADE
);

-- Quizzes
CREATE TABLE IF NOT EXISTS quizzes (
  id INT AUTO_INCREMENT PRIMARY KEY,
  title VARCHAR(255),
  description TEXT,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS questions (
  id INT AUTO_INCREMENT PRIMARY KEY,
  quiz_id INT NOT NULL,
  text TEXT,
  question_type VARCHAR(32) DEFAULT 'mcq',
  FOREIGN KEY (quiz_id) REFERENCES quizzes(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS choices (
  id INT AUTO_INCREMENT PRIMARY KEY,
  question_id INT NOT NULL,
  text TEXT,
  is_correct TINYINT DEFAULT 0,
  FOREIGN KEY (question_id) REFERENCES questions(id) ON DELETE CASCADE
);

-- Flashcards & Leitner
CREATE TABLE IF NOT EXISTS flashcards (
  id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT,
  front TEXT,
  back TEXT,
  box INT DEFAULT 1,
  next_review DATE,
  FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
);

-- Bookmarks and notes
CREATE TABLE IF NOT EXISTS bookmarks (
  id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT NOT NULL,
  type VARCHAR(32) NOT NULL,
  ref_id INT NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS notes (
  id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT NOT NULL,
  type VARCHAR(32) NOT NULL,
  ref_id INT NOT NULL,
  content TEXT,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Progress tracking
CREATE TABLE IF NOT EXISTS progress (
  id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT NOT NULL,
  lesson_id INT,
  percent INT DEFAULT 0,
  streak INT DEFAULT 0,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
  FOREIGN KEY (lesson_id) REFERENCES lessons(id) ON DELETE SET NULL
);

-- Study paths
CREATE TABLE IF NOT EXISTS study_paths (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(255),
  description TEXT
);

-- Sample seed rows
INSERT INTO lessons (title, slug, content, source) VALUES
('Giới thiệu Giáo Lý Hội Thánh Công Giáo', 'gioi-thieu-giao-ly', 'Nội dung mẫu...', 'CCC');

INSERT INTO bible_books (name_vi, name_en, testament, book_order) VALUES
('Gioan','John','NT',43);

INSERT INTO bible_verses (book_id, chapter, verse, text_vi, text_en) VALUES
(1,3,16,'Vì Thiên Chúa yêu thế gian...','For God so loved the world...');


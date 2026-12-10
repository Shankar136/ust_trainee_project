-- Assignment 4: ALTER TABLE, Indexes and Schema Design

USE library_practice;

-- Add a publisher column.
ALTER TABLE books
ADD COLUMN publisher VARCHAR(100);

DESCRIBE books;
SELECT * FROM books;

-- Increase the title length.
ALTER TABLE books
MODIFY COLUMN title VARCHAR(250) NOT NULL;

DESCRIBE books;
SELECT * FROM books;

-- Remove the practice column.
ALTER TABLE books
DROP COLUMN publisher;

DESCRIBE books;
SELECT * FROM books;

-- Index for faster author-based joins.
CREATE INDEX idx_books_author_id ON books(author_id);

-- Index for faster title-based searches.
CREATE INDEX idx_books_title ON books(title);

SHOW INDEX FROM books;

-- Task 2: Gym Management System

CREATE DATABASE IF NOT EXISTS gym_practice;
USE gym_practice;

CREATE TABLE members (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    age INT NOT NULL CHECK (age >= 18)
);

CREATE TABLE trainers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    specialization VARCHAR(100) NOT NULL
);

CREATE TABLE class_bookings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    member_id INT NOT NULL,
    trainer_id INT NOT NULL,
    class_name VARCHAR(100) NOT NULL,
    booking_time DATETIME NOT NULL,
    FOREIGN KEY (member_id) REFERENCES members(id)
        ON DELETE CASCADE,
    FOREIGN KEY (trainer_id) REFERENCES trainers(id)
        ON DELETE RESTRICT
);

CREATE INDEX idx_booking_time
ON class_bookings(booking_time);

SHOW TABLES;

DESCRIBE members;
DESCRIBE trainers;
DESCRIBE class_bookings;

SHOW CREATE TABLE class_bookings;

-- Design Note:
-- AUTO_INCREMENT primary keys provide unique and stable IDs.
-- CASCADE removes bookings when a member is deleted.
-- RESTRICT prevents deleting trainers with existing bookings.
-- The booking_time index supports date-based searches.

-- Reflection:
-- Both gym and trainee schemas use related tables and
-- foreign keys to maintain data integrity.
-- The hardest decision was choosing CASCADE for members.
-- I considered whether their bookings should remain
-- after their membership records are deleted.
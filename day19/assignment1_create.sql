-- Assignment 1: CREATE TABLE and Data Types

CREATE DATABASE IF NOT EXISTS library_practice;
USE library_practice;

CREATE TABLE authors (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    country VARCHAR(60)
);

CREATE TABLE books (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    published_year INT,
    isbn VARCHAR(20),
    author_id INT
);

-- VARCHAR(100) provides sufficient space for author names.
-- VARCHAR(200) accommodates longer book titles.

DESCRIBE authors;
DESCRIBE books;

INSERT INTO authors (id, name, country)
VALUES
    (1, 'George Orwell', 'United Kingdom'),
    (2, 'J.K. Rowling', 'United Kingdom');

INSERT INTO books (title, published_year, isbn, author_id)
VALUES
    ('1984', 1949, '9780451524935', 1),
    ('Animal Farm', 1945, '9780451526342', 1),
    ('Harry Potter', 1997, '9780747532699', 2);

SELECT * FROM authors;
SELECT * FROM books;

-- DESCRIBE authors:
-- Field   Type          Null  Key  Default  Extra
-- id      int           NO    PRI  NULL     auto_increment
-- name    varchar(100)  NO         NULL
-- country varchar(60)   YES        NULL

-- DESCRIBE books:
-- Field          Type          Null  Key  Default  Extra
-- id             int           NO    PRI  NULL     auto_increment
-- title          varchar(200)  NO         NULL
-- published_year int           YES        NULL
-- isbn           varchar(20)   YES        NULL
-- author_id      int           YES        NULL

-- Reflection:
-- In MySQL strict mode, inserting a string longer than
-- the VARCHAR limit produces an error.
-- Python strings do not have a predefined length limit.
-- Assignment 2: Constraints

USE library_practice;

DROP TABLE IF EXISTS books;

CREATE TABLE books (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    published_year INT NOT NULL CHECK (published_year BETWEEN 1450 AND 2100),
    isbn VARCHAR(20) NOT NULL UNIQUE,
    author_id INT,
    status VARCHAR(20) DEFAULT 'unrated'
);

-- Valid insert to test DEFAULT.
INSERT INTO books (title, published_year, isbn, author_id)
VALUES ('1984', 1949, '9780451524935', 1);

SELECT * FROM books;

-- Test 1: Duplicate ISBN.
INSERT INTO books (title, published_year, isbn, author_id)
VALUES ('Animal Farm', 1945, '9780451524935', 1);

-- Test 2: Missing title.
INSERT INTO books (published_year, isbn, author_id)
VALUES (1945, '9780451526342', 1);

-- Test 3: Invalid published year.
INSERT INTO books (title, published_year, isbn, author_id)
VALUES ('Old Book', 1200, '9780000000001', 1);

-- Test 4: NULL ISBN.
INSERT INTO books (title, published_year, isbn, author_id)
VALUES ('Harry Potter', 1997, NULL, 2);

-- Test 1: UNIQUE constraint
-- ERROR 1062 (23000): Duplicate entry '9780451524935' for key 'books.isbn'

-- Test 2: NOT NULL constraint
-- ERROR 1364 (HY000): Field 'title' doesn't have a default value

-- Test 3: CHECK constraint
-- ERROR 3819 (HY000): Check constraint 'books_chk_1' is violated.

-- Test 4: NOT NULL constraint
-- ERROR 1048 (23000): Column 'isbn' cannot be null

-- DEFAULT result: status = 'unrated'

-- Reflection:
-- Python validation provides immediate feedback to users.
-- Database constraints protect data even when someone
-- inserts records directly through SQL, bypassing the API.
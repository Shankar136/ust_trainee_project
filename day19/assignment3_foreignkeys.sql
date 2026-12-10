-- Assignment 3: Foreign Keys and Referential Integrity

USE library_practice;

ALTER TABLE books
MODIFY COLUMN author_id INT NOT NULL;

ALTER TABLE books
ADD CONSTRAINT fk_books_author
FOREIGN KEY (author_id) REFERENCES authors(id)
ON DELETE RESTRICT;

-- RESTRICT prevents deleting authors who still have books.
-- This protects existing book records.

SHOW CREATE TABLE books;

-- Test 1: Insert a book with a non-existent author.
INSERT INTO books (title, published_year, isbn, author_id)
VALUES ('Unknown Book', 2020, '9780000000002', 999);

-- Test 2: Delete an author who has books.
DELETE FROM authors WHERE id = 1;

-- Confirm that existing records are preserved.
SELECT * FROM authors;
SELECT * FROM books;

-- Test 1: Invalid foreign key
-- ERROR 1452 (23000): Cannot add or update a child row: a foreign key constraint fails
-- (`library_practice`.`books`, CONSTRAINT `fk_books_author`
-- FOREIGN KEY (`author_id`) REFERENCES `authors` (`id`) ON DELETE RESTRICT)

-- Test 2: Restricted parent deletion
-- ERROR 1451 (23000): Cannot delete or update a parent row: a foreign key constraint fails
-- (`library_practice`.`books`, CONSTRAINT `fk_books_author`
-- FOREIGN KEY (`author_id`) REFERENCES `authors` (`id`) ON DELETE RESTRICT)

-- Result: Both authors and the existing book remain unchanged.

-- Reflection:
-- RESTRICT is suitable for authors and books because
-- deleting an author should not remove their books.
-- CASCADE is suitable for trainees and submissions
-- when submissions are no longer needed after trainee deletion.
USE library_practice;

START TRANSACTION;

-- First book.
INSERT INTO books
(title, published_year, isbn, author_id, price)
VALUES ('Python Advanced', 2024, '220002', 3, 500);

SAVEPOINT book1;

-- Second book.
INSERT INTO books
(title, published_year, isbn, author_id, price)
VALUES ('SQL Advanced', 2025, '220003', 3, 800);

SAVEPOINT book2;

-- Third book with duplicate ISBN (intentional error).
INSERT INTO books
(title, published_year, isbn, author_id, price)
VALUES ('Flask Basics', 2025, '220003', 4, 650);

ROLLBACK TO SAVEPOINT book2;

-- Confirm first two books survived.
SELECT title, isbn FROM books
WHERE isbn IN ('220002', '220003');

-- Correct the third book.
INSERT INTO books
(title, published_year, isbn, author_id, price)
VALUES ('Flask Basics', 2025, '220004', 4, 650);

SAVEPOINT book3;

-- Verify before committing.
SELECT title, isbn, price FROM books
WHERE isbn IN ('220002', '220003', '220004');

COMMIT;

SELECT title, isbn, price FROM books
WHERE isbn IN ('220002', '220003', '220004');

-- Reflection:
-- ROLLBACK TO SAVEPOINT preserves earlier changes.
-- Normal ROLLBACK undoes the entire transaction.
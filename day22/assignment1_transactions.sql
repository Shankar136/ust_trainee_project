USE library_practice;

-- Transaction 1: Insert author and book.
START TRANSACTION;

INSERT INTO authors (name, country)
VALUES ('Author D', 'India');

SET @author_id = LAST_INSERT_ID();

INSERT INTO books
(title, published_year, isbn, author_id, price)
VALUES ('Advanced SQL', 2025, '220001', @author_id, 700);

-- Verify before committing.
SELECT * FROM authors WHERE id = @author_id;
SELECT * FROM books WHERE author_id = @author_id;

COMMIT;

-- Transaction 2: Demonstrate rollback.
START TRANSACTION;

SELECT title, price FROM books WHERE price IS NOT NULL;

UPDATE books SET price = price + 100
WHERE price IS NOT NULL;

SELECT title, price FROM books WHERE price IS NOT NULL;

ROLLBACK;

SELECT title, price FROM books WHERE price IS NOT NULL;

-- Reflection:
-- Transactions allow changes to be undone before COMMIT.
-- SELECT-first is still important to avoid incorrect updates.
-- After COMMIT, ROLLBACK cannot undo the changes.
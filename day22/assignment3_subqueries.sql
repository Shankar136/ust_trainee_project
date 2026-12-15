USE library_practice;

-- 1. Scalar subquery.
SELECT title, price FROM books
WHERE price > (SELECT AVG(price) FROM books);

-- 2. Table subquery using IN.
SELECT title FROM books
WHERE author_id IN (
    SELECT id FROM authors WHERE country = 'India'
);

-- 3. SELECT-list subquery.
SELECT title, price,
    (SELECT AVG(price) FROM books) AS overall_avg
FROM books;

-- 4. Derived table.
SELECT * FROM (
    SELECT author_id, AVG(price) AS avg_price
    FROM books GROUP BY author_id
) AS averages
WHERE avg_price > 600;

-- 5. Incorrect derived table without alias.
SELECT * FROM (
    SELECT author_id, AVG(price) AS avg_price
    FROM books GROUP BY author_id
);

-- Reflection:
-- A derived table requires an alias so the outer
-- query can identify and reference its result.
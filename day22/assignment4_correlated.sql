USE library_practice;

-- 1. Books priced above their own author's average.
SELECT b.title, b.price
FROM books AS b
WHERE b.price > (
    SELECT AVG(i.price)
    FROM books AS i
    WHERE i.author_id = b.author_id
);

-- 2. Equivalent derived-table JOIN.
SELECT b.title, b.price
FROM books AS b
JOIN (
    SELECT author_id, AVG(price) AS avg_price
    FROM books GROUP BY author_id
) AS a ON b.author_id = a.author_id
WHERE b.price > a.avg_price;

-- 3. Authors with more than one book.
SELECT a.name
FROM authors AS a
WHERE (
    SELECT COUNT(*)
    FROM books AS b
    WHERE b.author_id = a.id
) > 1;

-- The inner query depends on the outer author's ID.

-- Reflection:
-- The inner query uses the current outer row's author_id.
-- Its average can change for each author.
-- Therefore, it cannot produce one fixed answer independently.
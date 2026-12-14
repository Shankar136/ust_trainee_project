USE library_practice;

-- LEFT JOIN: All books, including those without reviews.
SELECT b.title, r.rating
FROM books AS b
LEFT JOIN reviews AS r ON b.id = r.book_id;

-- Count LEFT JOIN rows.
SELECT COUNT(*) AS joined_count
FROM books AS b
LEFT JOIN reviews AS r ON b.id = r.book_id;

-- Books without reviews.
SELECT b.title
FROM books AS b
LEFT JOIN reviews AS r ON b.id = r.book_id
WHERE r.id IS NULL;

-- RIGHT JOIN.
SELECT b.title, r.rating
FROM reviews AS r
RIGHT JOIN books AS b ON r.book_id = b.id;

-- Equivalent LEFT JOIN.
SELECT b.title, r.rating
FROM books AS b
LEFT JOIN reviews AS r ON b.id = r.book_id;

-- Reflection:
-- INNER JOIN cannot list books without reviews.
-- LEFT JOIN preserves unmatched books with NULL values.
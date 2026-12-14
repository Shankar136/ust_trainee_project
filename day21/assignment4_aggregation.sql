USE library_practice;

-- Total books.
SELECT COUNT(*) AS total_books FROM books;

-- Average and total ratings.
SELECT AVG(rating) AS avg_rating,
       SUM(rating) AS total_rating
FROM reviews;

-- Earliest and latest publication years.
SELECT MIN(published_year) AS earliest,
       MAX(published_year) AS latest
FROM books;

-- Insert a review with NULL rating.
INSERT INTO reviews (book_id, rating)
VALUES (4, NULL);

-- Compare COUNT functions.
SELECT COUNT(*) AS total_reviews,
       COUNT(rating) AS rated_reviews
FROM reviews;

-- COUNT(*) counts all rows.
-- COUNT(rating) excludes NULL values.

-- COUNT(*) returned 4, while COUNT(rating)
-- returned 3 because one rating is NULL.

-- Group by author.
SELECT a.name AS author, COUNT(*) AS book_count,
       AVG(b.published_year) AS avg_published_year
FROM authors AS a
JOIN books AS b ON a.id = b.author_id
GROUP BY a.id, a.name;

-- Incorrect use of WHERE with aggregate.
SELECT a.name, COUNT(*)
FROM authors AS a
JOIN books AS b ON a.id = b.author_id
WHERE COUNT(*) > 1
GROUP BY a.id, a.name;

-- Correct using HAVING.
SELECT a.name, COUNT(*) AS book_count
FROM authors AS a
JOIN books AS b ON a.id = b.author_id
GROUP BY a.id, a.name
HAVING COUNT(*) > 1;

-- Combined query.
SELECT a.name, COUNT(*) AS book_count
FROM authors AS a
JOIN books AS b ON a.id = b.author_id
WHERE b.published_year > 2000
GROUP BY a.id, a.name
HAVING COUNT(*) >= 2
ORDER BY book_count DESC;

-- Reflection:
-- WHERE filters individual rows.
-- GROUP BY groups books by author.
-- HAVING filters the grouped results.
-- ORDER BY sorts the final results.
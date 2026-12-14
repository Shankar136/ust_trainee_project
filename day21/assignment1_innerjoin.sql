USE library_practice;

-- Two-table INNER JOIN.
SELECT b.title, a.name AS author
FROM books AS b
INNER JOIN authors AS a ON b.author_id = a.id;

-- Create reviews table.
CREATE TABLE reviews (
    id INT PRIMARY KEY AUTO_INCREMENT,
    book_id INT NOT NULL,
    rating INT,
    FOREIGN KEY (book_id) REFERENCES books(id)
);

-- Insert sample reviews.
INSERT INTO reviews (book_id, rating)
VALUES (4, 5), (4, 4), (5, 5);

-- Three-table INNER JOIN.
SELECT a.name AS author, b.title, r.rating
FROM authors AS a
INNER JOIN books AS b ON a.id = b.author_id
INNER JOIN reviews AS r ON b.id = r.book_id;

-- Compare row counts.
SELECT COUNT(*) AS joined_count
FROM authors AS a
INNER JOIN books AS b ON a.id = b.author_id
INNER JOIN reviews AS r ON b.id = r.book_id;

SELECT COUNT(*) AS total_books FROM books;

-- Reflection:
-- INNER JOIN excludes books without reviews.
-- Books with multiple reviews appear multiple times.
-- Therefore, the joined count can differ from total books.


-- Actual results:
-- Total books: 5
-- Three-table INNER JOIN: 3 rows
-- Two books have reviews and three have no reviews.
-- Python Basics appears twice because it has two reviews.
-- INNER JOIN excludes books without matching reviews.
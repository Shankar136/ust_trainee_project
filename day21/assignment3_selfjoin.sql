 USE library_practice;

-- Add self-referencing foreign key.
ALTER TABLE authors ADD COLUMN mentor_id INT NULL;

ALTER TABLE authors
ADD FOREIGN KEY (mentor_id)
REFERENCES authors(id) ON DELETE SET NULL;

-- Assign mentor relationships.
SELECT * FROM authors WHERE id IN (3, 4);

UPDATE authors SET mentor_id = 1
WHERE id IN (3, 4);

-- Incorrect self-join without aliases.
SELECT name, name
FROM authors
LEFT JOIN authors ON mentor_id = id;

-- Correct self-join using aliases.
SELECT a.name AS author, m.name AS mentor
FROM authors AS a
LEFT JOIN authors AS m ON a.mentor_id = m.id;

-- Reflection:
-- LEFT JOIN includes authors without mentors.
-- INNER JOIN would exclude authors whose mentor_id is NULL.
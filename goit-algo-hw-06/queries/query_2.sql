-- 2) Знайти студента із найвищим середнім балом з певного предмета.
-- params: :subject_id
SELECT
    s.id,
    s.full_name,
    ROUND(AVG(g.grade), 2) AS avg_grade
FROM students s
JOIN grades g ON g.student_id = s.id
WHERE g.subject_id = :subject_id
GROUP BY s.id, s.full_name
ORDER BY avg_grade DESC
LIMIT 1;

-- 1) Знайти 5 студентів із найбільшим середнім балом з усіх предметів.
SELECT
    s.id,
    s.full_name,
    ROUND(AVG(g.grade), 2) AS avg_grade
FROM students s
JOIN grades g ON g.student_id = s.id
GROUP BY s.id, s.full_name
ORDER BY avg_grade DESC
LIMIT 5;

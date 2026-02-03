-- 8) Знайти середній бал, який ставить певний викладач зі своїх предметів.
-- params: :teacher_id
SELECT
    t.id AS teacher_id,
    t.full_name,
    ROUND(AVG(g.grade), 2) AS avg_grade_given
FROM teachers t
JOIN subjects sub ON sub.teacher_id = t.id
JOIN grades g ON g.subject_id = sub.id
WHERE t.id = :teacher_id
GROUP BY t.id, t.full_name;

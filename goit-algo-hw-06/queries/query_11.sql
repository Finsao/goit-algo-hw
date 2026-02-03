-- (Додаткове) 11) Середній бал, який певний викладач ставить певному студентові.
-- params: :teacher_id, :student_id
SELECT
    t.id AS teacher_id,
    t.full_name AS teacher_name,
    s.id AS student_id,
    s.full_name AS student_name,
    ROUND(AVG(g.grade), 2) AS avg_grade
FROM teachers t
JOIN subjects sub ON sub.teacher_id = t.id
JOIN grades g ON g.subject_id = sub.id
JOIN students s ON s.id = g.student_id
WHERE t.id = :teacher_id
  AND s.id = :student_id
GROUP BY t.id, t.full_name, s.id, s.full_name;

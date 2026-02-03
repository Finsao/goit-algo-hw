-- 9) Знайти список курсів, які відвідує студент.
-- params: :student_id
SELECT DISTINCT
    sub.id,
    sub.name
FROM grades g
JOIN subjects sub ON sub.id = g.subject_id
WHERE g.student_id = :student_id
ORDER BY sub.name;

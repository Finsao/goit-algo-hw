-- 10) Список курсів, які певному студенту читає певний викладач.
-- params: :student_id, :teacher_id
SELECT DISTINCT
    sub.id,
    sub.name
FROM grades g
JOIN subjects sub ON sub.id = g.subject_id
WHERE g.student_id = :student_id
  AND sub.teacher_id = :teacher_id
ORDER BY sub.name;

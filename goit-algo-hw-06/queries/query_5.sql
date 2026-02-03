-- 5) Знайти які курси читає певний викладач.
-- params: :teacher_id
SELECT
    sub.id,
    sub.name
FROM subjects sub
WHERE sub.teacher_id = :teacher_id
ORDER BY sub.name;

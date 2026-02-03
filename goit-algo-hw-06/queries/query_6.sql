-- 6) Знайти список студентів у певній групі.
-- params: :group_id
SELECT
    s.id,
    s.full_name
FROM students s
WHERE s.group_id = :group_id
ORDER BY s.full_name;

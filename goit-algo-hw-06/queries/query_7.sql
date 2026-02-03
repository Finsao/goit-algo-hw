-- 7) Знайти оцінки студентів у окремій групі з певного предмета.
-- params: :group_id, :subject_id
SELECT
    s.id AS student_id,
    s.full_name,
    g.grade,
    g.grade_date
FROM students s
JOIN grades g ON g.student_id = s.id
WHERE s.group_id = :group_id
  AND g.subject_id = :subject_id
ORDER BY s.full_name, g.grade_date;

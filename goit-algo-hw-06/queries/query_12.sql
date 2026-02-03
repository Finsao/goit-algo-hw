-- (Додаткове) 12) Оцінки студентів у певній групі з певного предмета на останньому занятті.
-- Під "останнім заняттям" маємо на увазі максимальну дату оцінки для цієї групи і предмета.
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
  AND g.grade_date = (
        SELECT MAX(g2.grade_date)
        FROM grades g2
        JOIN students s2 ON s2.id = g2.student_id
        WHERE s2.group_id = :group_id
          AND g2.subject_id = :subject_id
  )
ORDER BY s.full_name;

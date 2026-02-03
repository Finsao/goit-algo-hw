-- 3) Знайти середній бал у групах з певного предмета.
-- params: :subject_id
SELECT
    gr.id AS group_id,
    gr.name AS group_name,
    ROUND(AVG(g.grade), 2) AS avg_grade
FROM groups gr
JOIN students s ON s.group_id = gr.id
JOIN grades g ON g.student_id = s.id
WHERE g.subject_id = :subject_id
GROUP BY gr.id, gr.name
ORDER BY avg_grade DESC;

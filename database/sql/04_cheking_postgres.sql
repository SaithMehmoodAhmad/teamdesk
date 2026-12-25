EXPLAIN ANALYZE
SELECT id, title FROM tasks
WHERE org_id = 1 AND assignee_id = 7 AND status = 'todo'
ORDER BY created_at DESC LIMIT 20;
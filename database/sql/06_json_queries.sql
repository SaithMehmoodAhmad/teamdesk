UPDATE tasks SET meta = meta || '{"labels": ["bug","urgent"], "estimate_h": 3}'::jsonb
WHERE id = 42;

-- tasks that have the label "bug"
SELECT id, title FROM tasks WHERE meta -> 'labels' ? 'bug';

-- number out of jsonb
SELECT id, (meta ->> 'estimate_h')::int AS estimate FROM tasks WHERE meta ? 'estimate_h';
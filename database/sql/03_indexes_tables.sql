-- "my open tasks in this org, newest first"
CREATE INDEX tasks_org_assignee_status_idx
    ON tasks (org_id, assignee_id, status, created_at DESC);

-- foreign keys used in joins
CREATE INDEX tasks_project_id_idx ON tasks (project_id);

-- only index what you query often (partial index)
CREATE INDEX tasks_open_due_idx ON tasks (org_id, due_at)
    WHERE status <> 'done';

-- search inside jsonb
CREATE INDEX tasks_meta_gin_idx ON tasks USING gin (meta); 
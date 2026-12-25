ALTER TABLE projects ADD COLUMN deleted_at timestamptz;

-- uniqueness only among NON-deleted rows
CREATE UNIQUE INDEX projects_org_name_active_uq
    ON projects (org_id, lower(name))
    WHERE deleted_at IS NULL;
CREATE TABLE projects (
    id           bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    org_id       bigint NOT NULL REFERENCES organizations(id) ON DELETE CASCADE,
    name         text   NOT NULL,
    archived_at  timestamptz,
    created_at   timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE tasks (
    id           bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    org_id       bigint NOT NULL REFERENCES organizations(id) ON DELETE CASCADE,
    project_id   bigint NOT NULL REFERENCES projects(id)      ON DELETE CASCADE,
    title        text   NOT NULL CHECK (length(title) > 0),
    status       text   NOT NULL DEFAULT 'todo'CHECK (status IN ('todo','in_progress','done')),
    priority     smallint NOT NULL DEFAULT 3 CHECK (priority BETWEEN 1 AND 5),
    assignee_id  bigint REFERENCES users(id) ON DELETE SET NULL,
    start_at     timestamptz,
    due_at       timestamptz,
    meta         jsonb NOT NULL DEFAULT '{}'::jsonb,
    created_at   timestamptz NOT NULL DEFAULT now(),
    updated_at   timestamptz NOT NULL DEFAULT now(),
    CHECK (due_at IS NULL OR start_at IS NULL OR due_at >= start_at)
);
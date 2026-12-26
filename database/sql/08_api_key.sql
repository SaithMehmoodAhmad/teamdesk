CREATE TABLE api_keys (
    id          bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    org_id      bigint NOT NULL REFERENCES organizations(id) ON DELETE CASCADE,
    user_id     bigint NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    name        text   NOT NULL,
    prefix      text   NOT NULL,              -- first 8 chars, shown in UI
    key_hash    text   NOT NULL,              -- hash of the full key, never the key itself
    scopes      text[] NOT NULL DEFAULT '{}',
    last_used_at timestamptz,
    expires_at  timestamptz,
    revoked_at  timestamptz,
    created_at  timestamptz NOT NULL DEFAULT now()
);
CREATE UNIQUE INDEX api_keys_prefix_uq ON api_keys (prefix);
CREATE INDEX api_keys_org_idx ON api_keys (org_id);
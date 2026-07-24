CREATE TABLE IF NOT EXISTS crime_cases (
    id SERIAL PRIMARY KEY,
    fir_number VARCHAR(64) NOT NULL UNIQUE,
    title VARCHAR(240) NOT NULL,
    summary TEXT NOT NULL,
    crime_type VARCHAR(120) NOT NULL,
    status VARCHAR(60) NOT NULL,
    district VARCHAR(120) NOT NULL,
    police_station VARCHAR(160) NOT NULL,
    investigating_officer VARCHAR(160) NOT NULL,
    incident_date DATE NOT NULL,
    latitude NUMERIC(9, 6),
    longitude NUMERIC(9, 6),
    acts_sections TEXT NOT NULL DEFAULT '',
    modus_operandi TEXT NOT NULL DEFAULT '',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS ix_crime_cases_district_crime_type ON crime_cases (district, crime_type);
CREATE INDEX IF NOT EXISTS ix_crime_cases_incident_date ON crime_cases (incident_date);
CREATE INDEX IF NOT EXISTS ix_crime_cases_status ON crime_cases (status);
CREATE INDEX IF NOT EXISTS ix_crime_cases_police_station ON crime_cases (police_station);

CREATE TABLE IF NOT EXISTS case_entities (
    id SERIAL PRIMARY KEY,
    case_id INTEGER NOT NULL REFERENCES crime_cases(id) ON DELETE CASCADE,
    entity_type VARCHAR(80) NOT NULL,
    role VARCHAR(80) NOT NULL,
    name VARCHAR(180) NOT NULL,
    identifier VARCHAR(120),
    details TEXT NOT NULL DEFAULT ''
);

CREATE INDEX IF NOT EXISTS ix_case_entities_case_id ON case_entities (case_id);
CREATE INDEX IF NOT EXISTS ix_case_entities_entity_type_name ON case_entities (entity_type, name);
CREATE INDEX IF NOT EXISTS ix_case_entities_identifier ON case_entities (identifier);

CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(180) NOT NULL UNIQUE,
    full_name VARCHAR(180) NOT NULL,
    role VARCHAR(80) NOT NULL,
    password_hash VARCHAR(260) NOT NULL,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS ix_users_email ON users (email);
CREATE INDEX IF NOT EXISTS ix_users_role ON users (role);

CREATE TABLE IF NOT EXISTS conversations (
    id SERIAL PRIMARY KEY,
    title VARCHAR(180) NOT NULL DEFAULT 'Untitled investigation',
    language VARCHAR(20) NOT NULL DEFAULT 'en',
    context_summary TEXT NOT NULL DEFAULT '',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS conversation_messages (
    id SERIAL PRIMARY KEY,
    conversation_id INTEGER NOT NULL REFERENCES conversations(id) ON DELETE CASCADE,
    sender VARCHAR(40) NOT NULL,
    content TEXT NOT NULL,
    source_type VARCHAR(80) NOT NULL DEFAULT 'user_input',
    evidence_json TEXT NOT NULL DEFAULT '[]',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS ix_conversation_messages_conversation_id ON conversation_messages (conversation_id);

CREATE TABLE IF NOT EXISTS reports (
    id SERIAL PRIMARY KEY,
    report_type VARCHAR(80) NOT NULL,
    title VARCHAR(220) NOT NULL,
    prepared_by VARCHAR(160) NOT NULL DEFAULT 'Garuda',
    content_json TEXT NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS ix_reports_report_type ON reports (report_type);

CREATE TABLE IF NOT EXISTS audit_logs (
    id SERIAL PRIMARY KEY,
    actor VARCHAR(160) NOT NULL DEFAULT 'system',
    user_id INTEGER,
    action VARCHAR(120) NOT NULL,
    resource_type VARCHAR(120) NOT NULL,
    resource_id VARCHAR(120),
    ip_address VARCHAR(80),
    metadata_json TEXT NOT NULL DEFAULT '{}',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS ix_audit_logs_action ON audit_logs (action);
CREATE INDEX IF NOT EXISTS ix_audit_logs_resource_type ON audit_logs (resource_type);
CREATE INDEX IF NOT EXISTS ix_audit_logs_user_id ON audit_logs (user_id);

CREATE TABLE audit_logs (
    id SERIAL PRIMARY KEY,
    event_id UUID NOT NULL,
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    user_id VARCHAR(100),
    user_role VARCHAR(50),
    ip_address INET,
    action_type VARCHAR(50),
    query_text TEXT,
    trade_data JSONB,
    status VARCHAR(20),
    prev_hash TEXT,
    hash TEXT NOT NULL
);

-- Indexes for searchability
CREATE INDEX idx_user_id ON audit_logs(user_id);
CREATE INDEX idx_timestamp ON audit_logs(timestamp);
CREATE INDEX idx_action_type ON audit_logs(action_type);
CREATE INDEX idx_status ON audit_logs(status);
CREATE INDEX idx_trade_data ON audit_logs USING GIN(trade_data);
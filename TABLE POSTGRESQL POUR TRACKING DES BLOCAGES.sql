CREATE TABLE logistique.ip_blocks (
    id SERIAL PRIMARY KEY,
    ip VARCHAR(50),
    reason TEXT,
    blocked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    expires_at TIMESTAMP
);

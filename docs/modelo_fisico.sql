CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    full_name VARCHAR(120) NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    role VARCHAR(20) NOT NULL CHECK (role IN ('ADMIN', 'MANAGER')),
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE TABLE customers (
    id SERIAL PRIMARY KEY,
    full_name VARCHAR(120) NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    phone VARCHAR(40) NOT NULL,
    branch_code VARCHAR(20) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE TABLE accounts (
    id SERIAL PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers(id),
    current_balance NUMERIC(14,2) NOT NULL DEFAULT 0,
    avg_balance_3m NUMERIC(14,2) NOT NULL DEFAULT 0,
    currency VARCHAR(3) NOT NULL DEFAULT 'COP'
);

CREATE TABLE transactions (
    id SERIAL PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers(id),
    amount NUMERIC(14,2) NOT NULL,
    txn_date TIMESTAMP NOT NULL DEFAULT NOW(),
    txn_type VARCHAR(40) NOT NULL
);

CREATE TABLE segment_rules (
    id SERIAL PRIMARY KEY,
    segment VARCHAR(20) UNIQUE NOT NULL CHECK (segment IN ('Platinum', 'Gold', 'Silver')),
    min_avg_balance NUMERIC(14,2) NOT NULL DEFAULT 0,
    min_txn_count_30d INTEGER NOT NULL DEFAULT 0,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE TABLE segment_assignments (
    id SERIAL PRIMARY KEY,
    customer_id INTEGER UNIQUE NOT NULL REFERENCES customers(id),
    segment VARCHAR(20) NOT NULL CHECK (segment IN ('Platinum', 'Gold', 'Silver')),
    rule_id INTEGER REFERENCES segment_rules(id),
    assigned_at TIMESTAMP NOT NULL DEFAULT NOW()
);

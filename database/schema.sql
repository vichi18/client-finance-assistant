CREATE TABLE IF NOT EXISTS clients (
    client_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    industry VARCHAR(100),
    base_currency VARCHAR(3) DEFAULT 'CHF'
);

CREATE TABLE IF NOT EXISTS transactions (
    transaction_id SERIAL PRIMARY KEY,
    client_id INTEGER REFERENCES clients(client_id),
    transaction_date DATE NOT NULL,
    category VARCHAR(100),
    description TEXT,
    amount NUMERIC(12,2),
    currency VARCHAR(3)
);

CREATE TABLE IF NOT EXISTS invoices (
    invoice_id SERIAL PRIMARY KEY,
    client_id INTEGER REFERENCES clients(client_id),
    customer VARCHAR(100),
    amount NUMERIC(12,2),
    currency VARCHAR(3),
    issue_date DATE,
    due_date DATE,
    status VARCHAR(30)
);

CREATE TABLE IF NOT EXISTS meetings (
    meeting_id SERIAL PRIMARY KEY,
    client_id INTEGER REFERENCES clients(client_id),
    meeting_date DATE,
    notes TEXT
);

CREATE TABLE IF NOT EXISTS tasks (
    task_id SERIAL PRIMARY KEY,
    client_id INTEGER REFERENCES clients(client_id),
    description TEXT,
    due_date DATE,
    status VARCHAR(30),
    priority VARCHAR(20)
);
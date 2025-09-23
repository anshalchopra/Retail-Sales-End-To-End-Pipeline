DROP TABLE IF EXISTS customers;

CREATE TABLE IF NOT EXISTS customers (
	id UUID PRIMARY KEY DEFAULT gen_random_uuid(), 
	first_name TEXT NOT NULL, 
	last_name TEXT NOT NULL,
	province TEXT NOT NULL, 
	email TEXT UNIQUE NOT NULL,
	phone TEXT UNIQUE NOT NULL,
	password_hash TEXT NOT NULL, 
	created_at TIMESTAMPTZ DEFAULT now()
	);
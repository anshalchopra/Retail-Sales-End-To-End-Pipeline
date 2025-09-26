DROP TABLE IF EXISTS;

CREATE TABLE IF NOT EXISTS items (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    item TEXT, 
    category TEXT,
    color TEXT,
    cost NUMERIC, 
    price NUMERIC,
    quantity INTEGER  
);
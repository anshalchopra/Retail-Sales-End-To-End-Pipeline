DROP TABLE IF EXISTS sales;

CREATE TABLE IF NOT EXISTS sales (
    id UUID PRIMARY KEY DEFAULT get_random_uuid(),
    item_id UUID NOT NULL REFERENCES items(id)
    quantity INTEGER, 
    cost NUMERIC, 
    price NUMERIC, 
    cust_id NOT NULL REFERENCES customers(id), 
    timsetamp TIMESTAMPTZ DEFAULT now()
) 
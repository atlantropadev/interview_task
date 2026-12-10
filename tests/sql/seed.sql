PRAGMA foreign_keys = ON;

CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    username TEXT NOT NULL UNIQUE,
    country TEXT NOT NULL
);

CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    category TEXT NOT NULL,
    price_cents INTEGER NOT NULL
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER REFERENCES customers (id), -- NULL for guest checkout
    status TEXT NOT NULL CHECK (status IN ('pending', 'completed', 'cancelled')),
    ordered_at TEXT NOT NULL
);

CREATE TABLE order_items (
    order_id INTEGER NOT NULL REFERENCES orders (id),
    product_id INTEGER NOT NULL REFERENCES products (id),
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price_cents INTEGER NOT NULL, -- price actually paid, may differ from the list price
    PRIMARY KEY (order_id, product_id)
);

INSERT INTO customers (id, username, country) VALUES
    (1, 'standard_user', 'US'),
    (2, 'locked_out_user', 'DE'),
    (3, 'problem_user', 'PL'),
    (4, 'performance_glitch_user', 'US'),
    (5, 'error_user', 'DE'),
    (6, 'visual_user', 'PL');

INSERT INTO products (id, name, category, price_cents) VALUES
    (1, 'Sauce Labs Backpack', 'accessories', 2999),
    (2, 'Sauce Labs Bike Light', 'accessories', 999),
    (3, 'Sauce Labs Bolt T-Shirt', 'apparel', 1599),
    (4, 'Sauce Labs Fleece Jacket', 'apparel', 4999),
    (5, 'Sauce Labs Onesie', 'apparel', 799),
    (6, 'Test.allTheThings() T-Shirt (Red)', 'apparel', 1599);

INSERT INTO orders (id, customer_id, status, ordered_at) VALUES
    (1, 1, 'completed', '2026-01-05 10:15:00'),
    (2, 1, 'completed', '2026-02-11 18:40:00'),
    (3, 3, 'completed', '2026-01-20 09:00:00'),
    (4, 3, 'cancelled', '2026-02-02 14:30:00'),
    (5, 4, 'completed', '2026-02-14 21:05:00'),
    (6, 5, 'pending', '2026-03-01 08:20:00'),
    (7, NULL, 'completed', '2026-03-03 12:00:00');

INSERT INTO order_items (order_id, product_id, quantity, unit_price_cents) VALUES
    (1, 1, 1, 2999),
    (1, 2, 2, 999),
    (2, 4, 1, 4999),
    (3, 3, 2, 1599),
    (3, 5, 1, 799),
    (4, 4, 1, 4999),
    (5, 1, 1, 2399),
    (5, 3, 1, 1599),
    (5, 6, 1, 1599),
    (6, 5, 3, 799),
    (7, 5, 1, 799);

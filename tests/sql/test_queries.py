import sqlite3

import pytest

pytestmark = pytest.mark.sql


def test_products_under_20_dollars_cheapest_first(db: sqlite3.Connection) -> None:
    rows = db.execute(
        """
        SELECT name, price_cents
        FROM products
        WHERE price_cents < 2000
        ORDER BY price_cents, name
        """
    ).fetchall()

    assert rows == [
        ("Sauce Labs Onesie", 799),
        ("Sauce Labs Bike Light", 999),
        ("Sauce Labs Bolt T-Shirt", 1599),
        ("Test.allTheThings() T-Shirt (Red)", 1599),
    ]


def test_product_count_and_cheapest_price_per_category(db: sqlite3.Connection) -> None:
    rows = db.execute(
        """
        SELECT category, COUNT(*) AS products, MIN(price_cents) AS cheapest_cents
        FROM products
        GROUP BY category
        ORDER BY category
        """
    ).fetchall()

    assert rows == [("accessories", 2, 999), ("apparel", 4, 799)]


def test_customers_who_spent_over_50_dollars(db: sqlite3.Connection) -> None:
    rows = db.execute(
        """
        SELECT c.username, SUM(oi.quantity * oi.unit_price_cents) AS spent_cents
        FROM customers AS c
        JOIN orders AS o ON o.customer_id = c.id
        JOIN order_items AS oi ON oi.order_id = o.id
        WHERE o.status = 'completed'
        GROUP BY c.id, c.username
        HAVING SUM(oi.quantity * oi.unit_price_cents) > 5000
        ORDER BY spent_cents DESC
        """
    ).fetchall()

    assert rows == [("standard_user", 9996), ("performance_glitch_user", 5597)]


def test_customers_who_never_ordered(db: sqlite3.Connection) -> None:
    rows = db.execute(
        """
        SELECT username
        FROM customers
        WHERE id NOT IN (SELECT customer_id FROM orders)
        ORDER BY username
        """
    ).fetchall()

    assert rows == [("locked_out_user",), ("visual_user",)]


def test_best_selling_products_per_category(db: sqlite3.Connection) -> None:
    rows = db.execute(
        """
        WITH units_sold AS (
            SELECT p.category, p.name, SUM(oi.quantity) AS units
            FROM order_items AS oi
            JOIN orders AS o ON o.id = oi.order_id
            JOIN products AS p ON p.id = oi.product_id
            WHERE o.status = 'completed'
            GROUP BY p.id, p.category, p.name
        ),
        ranked AS (
            SELECT
                category,
                name,
                units,
                RANK() OVER (PARTITION BY category ORDER BY units DESC) AS sales_rank
            FROM units_sold
        )
        SELECT category, name, units
        FROM ranked
        WHERE sales_rank = 1
        ORDER BY category, name
        """
    ).fetchall()

    assert rows == [
        ("accessories", "Sauce Labs Backpack", 2),
        ("accessories", "Sauce Labs Bike Light", 2),
        ("apparel", "Sauce Labs Bolt T-Shirt", 3),
    ]

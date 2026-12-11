import sqlite3
from pathlib import Path

import pytest


@pytest.fixture
def db():
    """
    Open the shop database in read-only mode.
    Close the connection after each test.
    """
    database_path = (
        Path(__file__).resolve().parents[1] / "data" / "shop.db"
    )

    connection = sqlite3.connect(
        f"{database_path.as_uri()}?mode=ro",
        uri=True
    )

    try:
        yield connection
    finally:
        connection.close()


@pytest.mark.xfail(
    strict=True,
    reason="Known defect: orders reference non-existent customers"
)
def test_every_order_has_an_existing_customer(db):
    """
    Integrity rule: Every order must belong to an existing customer.
    Source: Our written data-integrity rule.
    """

    violations = db.execute("""
        SELECT orders.id, orders.customer_id
        FROM orders
        LEFT JOIN customers
            ON orders.customer_id = customers.id
        WHERE customers.id IS NULL
    """).fetchall()

    assert violations == [], (
        f"Orders linked to non-existent customers: {violations}"
    )


@pytest.mark.xfail(
    strict=True,
    reason="Known defect: duplicate customer email addresses exist"
)
def test_customer_emails_are_unique(db):
    """
    Integrity rule: No two customers should share an email address.
    Source: Our written data-integrity rule.
    """

    violations = db.execute("""
        SELECT email, COUNT(*)
        FROM customers
        GROUP BY email
        HAVING COUNT(*) > 1
    """).fetchall()

    assert violations == [], (
        f"Duplicate customer emails found: {violations}"
    )


@pytest.mark.xfail(
    strict=True,
    reason="Known defect: order items contain zero or negative quantities"
)
def test_order_item_quantities_are_positive(db):
    """
    Integrity rule: Every order item must have a quantity greater than zero.
    Source: Our written data-integrity rule.
    """

    violations = db.execute("""
        SELECT id, quantity
        FROM order_items
        WHERE quantity IS NULL OR quantity <= 0
    """).fetchall()

    assert violations == [], (
        f"Order items with invalid quantities: {violations}"
    )
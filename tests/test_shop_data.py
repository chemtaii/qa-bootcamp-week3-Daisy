import pytest


@pytest.mark.xfail(
    strict=True,
    reason="Known database defect: some orders reference customers that do not exist."
)
def test_every_order_has_a_customer(db):
    # Every order must belong to an existing customer
    cursor = db.execute("""
        SELECT o.*
        FROM orders o
        LEFT JOIN customers c ON o.customer_id = c.id
        WHERE c.id IS NULL;
    """)

    violations = cursor.fetchall()

    assert violations == [], (
        f"Found {len(violations)} orders without an existing customer: "
        f"{violations}"
    )


@pytest.mark.xfail(
    strict=True,
    reason="Known database defect: some customers share email addresses."
)
def test_customer_emails_are_unique(db):
    # No two customers should share an email address
    cursor = db.execute("""
        SELECT *
        FROM customers
        WHERE email IN (
            SELECT email
            FROM customers
            GROUP BY email
            HAVING COUNT(*) > 1
        );
    """)

    violations = cursor.fetchall()

    assert violations == [], (
        f"Found {len(violations)} customer records with duplicate email "
        f"addresses: {violations}"
    )
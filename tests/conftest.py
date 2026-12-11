import pytest
import requests
import sqlite3
from pathlib import Path


BASE_URL = "https://api.practicesoftwaretesting.com"


@pytest.fixture
def cart():
    # Create a new cart
    response = requests.post(
        f"{BASE_URL}/carts",
        timeout=10
    )

    assert response.status_code == 201

    cart_id = response.json()["id"]

    # Give the cart ID to the test
    yield cart_id

    # Delete the cart after the test finishes
    delete_response = requests.delete(
        f"{BASE_URL}/carts/{cart_id}",
        timeout=10
    )

    assert delete_response.status_code == 204


@pytest.fixture
def db():
    # Locate the database file
    db_path = Path(__file__).resolve().parent.parent / "data" / "shop.db"

    # Open the database in read-only mode
    connection = sqlite3.connect(
        db_path.as_uri() + "?mode=ro",
        uri=True
    )

    try:
        yield connection
    finally:
        connection.close()
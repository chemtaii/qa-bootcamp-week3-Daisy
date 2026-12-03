import requests


BASE_URL = "https://api.practicesoftwaretesting.com"

PRODUCT_ID = "01M8XEPE26YE03ATGF1H0GWDPZ"


def test_adding_product_to_cart_works(cart):
    print("Cart ID:", cart)

    # Add a product to the cart
    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={
            "product_id": PRODUCT_ID,
            "quantity": 1
        },
        timeout=10
    )

    assert response.status_code == 200
    assert response.json()["result"] == "item added or updated"

    # Retrieve the cart
    cart_response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        timeout=10
    )

    assert cart_response.status_code == 200

    cart_data = cart_response.json()

    # Check that the product is in the cart
    assert any(
        item["product_id"] == PRODUCT_ID
        for item in cart_data["cart_items"]
    )


def test_missing_quantity_is_rejected(cart):
    print("Cart ID:", cart)

    # Attempt to add a product without specifying quantity
    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={
            "product_id": PRODUCT_ID
        },
        headers={
            "Accept": "application/json"
        },
        timeout=10
    )

    print("Missing quantity response:", response.text)

    assert response.status_code == 422
    assert "quantity" in response.text.lower()
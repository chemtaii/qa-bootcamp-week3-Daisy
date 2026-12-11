import requests

BASE_URL = "https://api.practicesoftwaretesting.com"


def test_adding_product_to_cart_works(cart):
    print("Cart ID:", cart)

    # Get an available product from the Products API
    products_response = requests.get(
        f"{BASE_URL}/products",
        timeout=10
    )

    assert products_response.status_code == 200

    products_data = products_response.json()
    first_product = products_data["data"][0]
    product_id = first_product["id"]

    print("Product selected:", first_product["name"])
    print("Product ID:", product_id)

    # Add the product to the cart
    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={
            "product_id": product_id,
            "quantity": 1
        },
        timeout=10
    )

    print("Add product status:", response.status_code)
    print("Add product response:", response.text)

    assert response.status_code == 200
    assert response.json()["result"] == "item added or updated"

    # Confirm the product was added
    cart_response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        timeout=10
    )

    assert cart_response.status_code == 200

    cart_data = cart_response.json()

    assert any(
        item["product_id"] == product_id
        for item in cart_data["cart_items"]
    )


def test_missing_quantity_is_rejected(cart):
    print("Cart ID:", cart)

    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={"product_id": "01M8XEPE26YE03ATGF1H0GWDPZ"},
        headers={"Accept": "application/json"},
        timeout=10
    )

    print("Missing quantity response:", response.text)

    assert response.status_code == 422
    assert "quantity" in response.text.lower()
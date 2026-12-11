import pytest
from profile_validator import is_notified


@pytest.mark.parametrize(
    "user, expected",
    [
        (
            {
                "id": 1,
                "username": "Daisy",
                "settings": {
                    "notifications": True
                }
            },
            True
        ),
        (
            {
                "id": 2,
                "username": "Chemakike"
            },
            False
        ),
        (
            {
                "id": 3,
                "username": "Chemtai",
                "settings": {}
            },
            False
        ),
        (
            {
                "id": 4,
                "username": "TestUser",
                "settings": {
                    "notifications": False
                }
            },
            False
        )
    ]
)
def test_is_notified(user, expected):
    assert is_notified(user) is expected
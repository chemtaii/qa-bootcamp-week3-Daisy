# Three test users

# Notifications set
user1 = {
    "id": 1,
    "username": "Daisy",
    "settings": {
        "notifications": True
    }
}

# No settings
user2 = {
    "id": 2,
    "username": "Chemakike"
}

# Settings but no notifications
user3 = {
    "id": 3,
    "username": "Chemtai",
    "settings": {}
}


# Function to safely check notifications
def is_notified(user):
    settings = user.get("settings", {})
    return settings.get("notifications", False)


# Print results
print("User 1:", is_notified(user1))
print("User 2:", is_notified(user2))
print("User 3:", is_notified(user3))
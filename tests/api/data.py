from faker import Faker


faker = Faker()

def generate_user():
    return {
        "email": faker.unique.email(),
        "password": faker.password(length=10),
        "name": faker.first_name()
    }

INVALID_USER = {
    "email": "wrong_user@yandex.ru",
    "password": "wrongpass"
}

EMPTY_FIELDS_USER = {
    "email": "",
    "password": "",
    "name": ""
}

VALID_INGREDIENTS = [
    "61c0c5a71d1f82001bdaaa6d", 
    "61c0c5a71d1f82001bdaaa6f" 
]

INVALID_INGREDIENTS = ["invalid_hash"]

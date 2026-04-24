import requests
from faker import Faker

BASE_URL = "https://stellarburgers.education-services.ru"

fake = Faker()

def generate_user_data():
    return {
        "email": fake.email(),
        "password": fake.password(length=8),
        "name": fake.first_name()
    }

def create_unique_user(user_data):
    url = f"{BASE_URL}/api/auth/register"
    response = requests.post(url, json=user_data)
    return response
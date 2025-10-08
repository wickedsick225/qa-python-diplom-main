import requests
from .endpoints import URLS

class ApiHelper:
    
    @staticmethod
    def register_user(user_data):
        response = requests.post(URLS.CREATE_USER, json=user_data)
        return response

    def login_user(data):
        return requests.post(URLS.LOGIN_USER, json=data)

    def create_order(data, token=None):
        headers = {"Authorization": token} if token else {}
        return requests.post(URLS.CREATE_ORDER, json=data, headers=headers)

    def get_ingredients():
        return requests.get(URLS.INGREDIENTS)

    @staticmethod
    def delete_user(token):
        headers = {"Authorization": token}
        return requests.delete(URLS.DELETE_USER, headers=headers)
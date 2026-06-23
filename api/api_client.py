import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

import requests
import allure
from faker import Faker

from utils.urls import ApiUrls


class ApiClient:
    """
    Базовый API клиент для предоставления методов работы с API
    """

    def __init__(self, base_url, token=None):
        self.base_url = base_url
        self.session = requests.Session()

        if token:
            self.set_token(token)

    def set_token(self, token):
        """
        Установка токена для аутентификации
        """
        self.token = token
        self.session.headers.update({"Authorization": f"{token}"})

    def _make_request(self, method, endpoint, **kwargs):
        """
        Общий метод для создания запроса
        """
        url = f"{self.base_url}{endpoint}"
        responce = self.session.request(method, url, **kwargs)
        return responce

    @allure.step("Отправка GET запроса")
    def get(self, endpoint, params=None, headers=None):
        """
        GET запрос
        """
        return self._make_request("GET", endpoint, params=params, headers=headers)

    @allure.step("Отправка POST запроса")
    def post(self, endpoint, data=None, params=None, headers=None):
        """
        POST запрос
        """
        return self._make_request(
            "POST", endpoint, data=data, params=params, headers=headers
        )

    @allure.step("Отправка PUT запроса")
    def put(self, endpoint, data=None, params=None, headers=None):
        """
        PUT запрос
        """
        return self._make_request(
            "PUT", endpoint, data=data, params=params, headers=headers
        )

    @allure.step("Отправка PATCH запроса")
    def patch(self, endpoint, data=None, json=None, headers=None):
        """
        PATCH запрос
        """
        return self._make_request(
            "PATCH", endpoint, data=data, json=json, headers=headers
        )

    @allure.step("Отправка DELETE запроса")
    def delete(self, endpoint, headers=None):
        """
        DELETE запрос
        """
        return self._make_request("DELETE", endpoint, headers=headers)
    
    @allure.step('Генерация данных для регистрации пользователя')
    def create_user_data(self):
        '''
        Создание рандомных данных для регистрации курьера
        '''
        faker = Faker()
        data = {
            'email': faker.email(),
            'password': faker.password(),
            'name': faker.name()
        }
        return data
    
    @allure.step('Регистрация пользователя')
    def user_registration(self, data):
        response = self.post(ApiUrls.CREATE_USER, data=data)
        return response

    @allure.step('Авторизация пользователя')
    def user_login(self, data):
        response = self.post(ApiUrls.LOGIN_USER, data=data)
        return response

    @allure.step('Выход из аккаунта')
    def user_log_out(self, headers):
        response = self.post(ApiUrls.LOGIN_USER, headers=headers)
        return response

    @allure.step('Удаление пользователя')
    def delete_user(self, headers):
        response = self.delete(ApiUrls.DELETE_USER, headers=headers)

    @allure.step('Создание заказа')
    def make_order(self, data, headers):
        response = self.post(ApiUrls.CREATE_ORDER, data=data, headers=headers)
        return response



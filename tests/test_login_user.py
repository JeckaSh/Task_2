import pytest
import allure

from utils.urls import ApiUrls
from utils.data import ApiMessages

class TestLoginUser:

    @allure.title('Позитивная проверка авторизации пользователя')
    def test_login_user_positive(self, api, create_user_fixture):

        data = {'email': create_user_fixture['email'],
                'password': create_user_fixture['password'],}

        response = api.post(ApiUrls.LOGIN_USER, data=data)

        assert response.status_code == 200
        
        body = response.json()

        assert body['success'] == True

        log_out_headers = {'token': body['refreshToken']}
        api.user_log_out(log_out_headers)

    @allure.title('Проверка авторизации пользователя с некорректными данными')
    @pytest.mark.parametrize('missing_field, error_message', [
        ('email', ApiMessages.LOGIN_ERROR),
        ('password', ApiMessages.LOGIN_ERROR)
    ])
    def test_login_user_invalid_data(self, api, create_user_fixture, missing_field, error_message):
        data = {'email': create_user_fixture[missing_field],
                'password': create_user_fixture[missing_field],}
        
        response = api.post(ApiUrls.LOGIN_USER, data=data)

        assert response.status_code == 401

        body = response.json()

        assert body['message'] == error_message
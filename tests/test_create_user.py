import pytest
import allure

from utils.urls import ApiUrls
from utils.data import ApiMessages

class TestCreateUser:
    
    @allure.title('Позитивная проверка регистрации нового пользователя')
    def test_create_new_user_positive(self, api):
        data = api.create_user_data()

        response = api.user_registration(data)

        assert response.status_code == 200

        body = response.json()

        assert body['success'] == True

        headers = {'accessToken': body['accessToken']} 
        api.delete_user(headers)

    @allure.title('Проверка регистрации дубликата пользователя')
    def test_create_duplicate_user(self, api):
        data = api.create_user_data()

        first_response = api.post(ApiUrls.CREATE_USER, data=data)
        second_response = api.post(ApiUrls.CREATE_USER, data=data)

        assert second_response.status_code == 403

        body = second_response.json()

        assert body['message'] == ApiMessages.USER_ALREADY_EXISTS

        user_del = first_response.json()
        headers = {'accessToken': user_del['accessToken']} 
        api.delete_user(headers)

    @allure.title('Проверка регистрации пользователя без заполнения обязательных полей')
    @pytest.mark.parametrize('missing_field, error_message', [
        ('email', ApiMessages.NEED_REQUIRED_FIELD),
        ('password', ApiMessages.NEED_REQUIRED_FIELD),
        ('name', ApiMessages.NEED_REQUIRED_FIELD)
    ])
    def test_create_user_without_required_field(self, api, missing_field, error_message):
        data = api.create_user_data()

        del data[missing_field]

        response = api.post(ApiUrls.CREATE_USER, data=data)

        assert response.status_code == 403

        body = response.json()

        assert body['message'] == error_message
import allure
from faker import Faker

from utils.urls import ApiUrls
from utils.data import ApiMessages

class TestChangeUserData:

    @allure.title('Тестирование изменения имени авторизованного пользователя')
    def test_change_user_name_with_auth(self, api, create_user_fixture):
        data = {'email': create_user_fixture['email'],
                'password': create_user_fixture['password'],}

        response = api.user_login(data)

        auth = response.json()

        token = auth['accessToken']

        faker = Faker()
        name = faker.name()

        patch_data = {'name': name}
        headers = {'authorization': token}

        patch = api.patch(ApiUrls.GET_USER_DATA, data=patch_data, headers=headers)

        assert patch.status_code == 200

        assert patch.json()['user']['name'] == name

        log_out_headers = {'token': auth['refreshToken']}
        api.user_log_out(log_out_headers)

    @allure.title('Тестирование изменения email авторизованного пользователя')
    def test_change_user_email_with_auth(self, api, create_user_fixture):
        data = {'email': create_user_fixture['email'],
                'password': create_user_fixture['password'],}

        response = api.user_login(data)

        auth = response.json()

        token = auth['accessToken']

        faker = Faker()
        email = faker.email()

        patch_data = {'email': email}
        headers = {'authorization': token}

        patch = api.patch(ApiUrls.GET_USER_DATA, data=patch_data, headers=headers)

        assert patch.status_code == 200

        assert patch.json()['user']['email'] == email

        log_out_headers = {'token': auth['refreshToken']}
        api.user_log_out(log_out_headers)    

    @allure.title('Тестирование изменения данных пользователя без авторизации')
    def test_change_user_data_without_auth(self, api, create_user_fixture):
        faker = Faker()
        name = faker.name()
        email = faker.email()

        patch_data = {'name': name, 'email': email}

        patch = api.patch(ApiUrls.GET_USER_DATA, data=patch_data)

        assert patch.status_code == 401

        json = patch.json()

        assert json['message'] == ApiMessages.NEED_AUTH
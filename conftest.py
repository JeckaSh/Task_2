import pytest

from api.api_client import ApiClient
from utils.urls import ApiUrls

@pytest.fixture
def api():
    api = ApiClient(ApiUrls.BASE_URL)

    yield api

    api.session.close()

@pytest.fixture
def create_user_fixture(api):
    data = api.create_user_data()

    response = api.user_registration(data)

    json = response.json()

    body = {'email': data['email'], 'password': data['password'], 'name': data["name"]}
    headers = {'accessToken': json['accessToken']}    

    yield body

    api.delete_user(headers)

@pytest.fixture
def user_with_auth(api, create_user_fixture):
    
    body = {'email': create_user_fixture['email'],
                'password': create_user_fixture['password'],}

    login_user = api.user_login(body)

    login = login_user.json()

    headers = {'accessToken': login['accessToken']}

    yield login

    log_out_headers = {'token': login['refreshToken']}

    api.user_log_out(log_out_headers)

    api.delete_user(headers)

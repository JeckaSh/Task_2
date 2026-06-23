import allure

from utils.urls import ApiUrls
from utils.data import ApiMessages

class TestGetOrders:

    @allure.title('Проверка получения списка заказов авторизованного пользователя')
    def test_get_user_orders_with_auth(self, api, user_with_auth):
        get_ingredients = api.get(ApiUrls.GET_INGREDIENTS_DATA)

        ingredients_list = get_ingredients.json()['data']

        bun_id = next((item['_id'] for item in ingredients_list if item['type'] == 'bun'), None)
        sauce_id = next((item['_id'] for item in ingredients_list if item['type'] == 'sauce'), None)
        main_id = next((item['_id'] for item in ingredients_list if item['type'] == 'main'), None)

        data = {"ingredients": [bun_id, sauce_id, main_id]}

        token = {'authorization': user_with_auth['accessToken']}

        api.make_order(data, token)

        response = api.get(ApiUrls.GET_USER_ORDERS, headers=token)

        assert response.status_code == 200

        json = response.json()

        assert len(json['orders']) == 1

    @allure.title('Проверка получения списка заказов без авторизации')
    def test_get_user_orders_without_auth(self, api):
        response = api.get(ApiUrls.GET_USER_ORDERS)

        json = response.json()

        assert response.status_code == 401
        assert json['message'] == ApiMessages.NEED_AUTH
import allure

from utils.urls import ApiUrls
from utils.data import ApiMessages


class TestCreateOrder:
    
    @allure.title('Позитивная проверка создания заказа')
    def test_create_order_positive(self, api, user_with_auth):
        get_ingredients = api.get(ApiUrls.GET_INGREDIENTS_DATA)

        ingredients_list = get_ingredients.json()['data']

        bun_id = next((item['_id'] for item in ingredients_list if item['type'] == 'bun'), None)
        sauce_id = next((item['_id'] for item in ingredients_list if item['type'] == 'sauce'), None)
        main_id = next((item['_id'] for item in ingredients_list if item['type'] == 'main'), None)

        data = {"ingredients": [bun_id, sauce_id, main_id]}

        token = {'authorization': user_with_auth['accessToken']}

        order = api.make_order(data, token)

        assert order.status_code == 200


    @allure.title('Проверка создания заказа без авторизации')
    def test_create_order_without_auth(self, api):
        get_ingredients = api.get(ApiUrls.GET_INGREDIENTS_DATA)

        ingredients_list = get_ingredients.json()['data']

        bun_id = next((item['_id'] for item in ingredients_list if item['type'] == 'bun'), None)
        sauce_id = next((item['_id'] for item in ingredients_list if item['type'] == 'sauce'), None)
        main_id = next((item['_id'] for item in ingredients_list if item['type'] == 'main'), None)

        data = {"ingredients": [bun_id, sauce_id, main_id]}

        order = api.post(ApiUrls.CREATE_ORDER, data=data)

        assert order.status_code == 200

    @allure.title('Проверка создания заказа без ингредиентов')
    def test_create_order_without_ingredients(self, api, user_with_auth):
        token = {'authorization': user_with_auth['accessToken']}
        
        order = api.post(ApiUrls.CREATE_ORDER, headers=token)

        assert order.status_code == 400

        json = order.json()

        assert json['message'] == ApiMessages.NEED_INGREDIENTS


    @allure.title('Проверка создания заказа с некорректным хешем ингредиентов')
    def test_create_order_with_invalid_ingredients_hash(self, api, user_with_auth): 
        data = {'ingredients': ['incorrect_hash']}

        token = {'authorization': user_with_auth['accessToken']}

        order = api.post(ApiUrls.CREATE_ORDER, data=data, headers=token)

        assert order.status_code == 500
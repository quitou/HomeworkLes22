import requests
from constants import URL
from constants import HEADERS
from endpoints.enpoints_handler import Endpoint

class UpdateObj(Endpoint):
    response_json = None
    put_name = None
    put_year = None
    put_price = None
    body = {
        "name": "Apple MacBook Pro 32",
        "data": {
            "year": 2119,
            "price": 2.99,
            "CPU model": "Intel Core i9",
            "Hard disk size": "1 TB",
            "color": "silver"
        }
    }
    patch_name = None
    def response_new(self):
        response = self.new_post_add_obj()
        url_id_obj = f'{URL}/{response.json()['id']}'
        self.response_json = response.json()
        return url_id_obj


    def update_object(self):
        try:
            response_put = requests.put(self.response_new(),json=self.body,headers=HEADERS)
            self.status = response_put.status_code
            self.put_name = response_put.json()['name']
            self.put_year = response_put.json()['data']['year']
            self.put_price = response_put.json()['data']['price']
            self.delete_new_obj(self.response_new())
        except (requests.exceptions.RequestException, Exception) as err:
            print('Ошибка', err)

    def partially_update_obj(self):
        try:
            body_patch = {
                            "name": "Apple MacBook Pro 16 (Updated Name)"
                        }
            response_patch = requests.patch(self.response_new(),json=body_patch, headers=HEADERS)
            self.status = response_patch.status_code
            self.patch_name = response_patch.json()['name']
            self.delete_new_obj(self.response_new())
        except (requests.exceptions.RequestException, Exception) as err:
            print('Ошибка', err)

    def check_update_info(self):
        assert self.put_name == self.body['name'], 'Name object is incorrect'
        assert self.put_year == self.body['data']['year'], 'Year object is incorrect'
        assert self.put_price == self.body['data']['price'], 'Price object is incorrect'

    def check_partially_update_obj(self):
        assert self.patch_name == "Apple MacBook Pro 16 (Updated Name)", 'Name object is incorrect'

    def clear(self):
        self.delete_new_obj(self.response_json['id'])

import requests
from constants import URL
from constants import HEADERS



class Endpoint:
    status = None


    def check_response_status_is_ok(self):
        assert self.status == 200, 'Status code is incorrect'

    def new_post_add_obj(self):
        body = {
            "name": "Apple MacBook Pro 16/5",
            "data": {
                "year": 2019,
                "price": 1849.99,
                "CPU model": "Intel Core i9",
                "Hard disk size": "1 TB"
        }}
        try:
            return requests.post(URL,json=body,headers=HEADERS)
        except requests.exceptions.RequestException as err:
            print('Ошибка: ',err)

    def delete_new_obj(self, id_obj):
        try:
            requests.delete(f'{URL}/{id_obj}')
        except requests.exceptions.RequestException as err:
            print('Ошибка: ',err)

import requests
from constants import URL
from endpoints.enpoints_handler import Endpoint
import random

class GetInformationObj(Endpoint):
    single_id = None
    single_id_get = None
    many_id = None
    many_id_get = None

    def try_response_obj(self):
        try:
            response = requests.get(URL)
            return response
        except Exception as e:
            print(f'Ошибка при запросе: {e}')
            return None


    def get_info_all_obj(self):
        response = self.try_response_obj()
        self.status = response.status_code

    def get_many_obj(self):
        try:
            response = self.try_response_obj().json()
            last_id = int(response[-1]['id'])
            list_id = [int(random.randrange(1, last_id + 1)) for _ in range(3)]

            params = '&'.join([f'id={obj_id}' for obj_id in list_id])
            full_url = f"{URL}?{params}"
            response_get_id = requests.get(full_url)
            self.status = response_get_id.status_code
            self.many_id = list_id
            self.many_id_get = [int(item['id']) for item in response_get_id.json()]
        except (requests.exceptions.RequestException, Exception) as err:
            print('Ошибка', err)

    def get_single_obj(self):
        try:
            response = self.try_response_obj()
            self.status = response.status_code
            params = random.randrange(1, int(response.json()[-1]['id']) + 1)
            response_get_one_id = requests.get(f'{URL}/{params}')
            self.status = response_get_one_id.status_code
            self.single_id = params
            self.single_id_get = int(response_get_one_id.json()['id'])
        except (requests.exceptions.RequestException, Exception) as err:
            print('Ошибка', err)

    def check_single_id_same_as_sent(self):
        assert self.single_id == self.single_id_get, 'id  object is incorrect'

    def check_many_id_same_as_sent(self):
        assert self.many_id == self.many_id_get, 'id  objects is incorrect'

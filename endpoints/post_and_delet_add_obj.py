import requests
from constants import URL
from constants import HEADERS
from endpoints.enpoints_handler import Endpoint


class PostAddObj(Endpoint):

    response_json = None

    def post_add_obj(self):
        response = self.new_post_add_obj()
        self.status = response.status_code
        self.response_json = response.json()



    def clear(self):
        self.delete_new_obj(self.response_json['id'])

    def check_response_data_same_as_sent(self):
        assert self.response_json["name"] == "Apple MacBook Pro 16/5", 'Name object is incorrect'
        assert self.response_json["data"]["year"] == 2019, 'Year object is incorrect'
        assert self.response_json["data"]["price"] == 1849.99, 'Price object is incorrect'
        assert self.response_json["data"]["Hard disk size"] == "1 TB", 'Hard disk size object is incorrect'

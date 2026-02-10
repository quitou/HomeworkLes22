import pytest
from endpoints.get_info_endpoind import GetInformationObj
from endpoints.post_and_delet_add_obj import PostAddObj
from  endpoints.update_obj_endpoind import UpdateObj

@pytest.fixture(scope='session')
def start_test():
    print('Start testing')
    yield
    print('Testing completed')

@pytest.fixture()
def get_info_endp():
    return GetInformationObj()

@pytest.fixture()
def post_add_obj():
    return PostAddObj()

@pytest.fixture()
def put_update_obj():
    return UpdateObj()

import pytest


@pytest.mark.medium
def test_get_all_obj(get_info_endp):
    get_info_endp.get_info_all_obj()
    get_info_endp.check_response_status_is_ok()

@pytest.mark.medium
def test_get_many_obj(get_info_endp):
    get_info_endp.get_many_obj()
    get_info_endp.check_response_status_is_ok()
    get_info_endp.check_many_id_same_as_sent()

@pytest.mark.medium
def test_get_single_obj(get_info_endp):
    get_info_endp.get_single_obj()
    get_info_endp.check_response_status_is_ok()
    get_info_endp.check_single_id_same_as_sent()

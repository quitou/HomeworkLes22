import pytest

@pytest.mark.critical
def test_add_post_obj(post_add_obj):
    post_add_obj.post_add_obj()
    post_add_obj.check_response_status_is_ok()
    post_add_obj.check_response_data_same_as_sent()
    post_add_obj.clear()

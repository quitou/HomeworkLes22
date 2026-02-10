import pytest

@pytest.mark.critical
def test_put_obj(put_update_obj):
    put_update_obj.update_object()
    put_update_obj.check_response_status_is_ok()
    put_update_obj.check_update_info()
    put_update_obj.clear()

@pytest.mark.critical
def test_patch_obj(put_update_obj):
    put_update_obj.partially_update_obj()
    put_update_obj.check_response_status_is_ok()
    put_update_obj.check_partially_update_obj()
    put_update_obj.clear()

import pytest
from crisp import update_status

def test_invalid_status():
    result = {"investigation_status": "PENDING"}

    with pytest.raises(ValueError):
        update_status(result, "BOSS")

def test_valid_status():
    result = {"investigation_status": "PENDING"}

    updated_result = update_status(result, "IN_PROGRESS")

    assert updated_result["investigation_status"] == "IN_PROGRESS"
    assert result["investigation_status"] == "PENDING"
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

def test_valid_transition():
    result = {"investigation_status": "PENDING"}

    updated_result = update_status(result, "IN_PROGRESS")

    assert updated_result["investigation_status"] == "IN_PROGRESS"
    assert result["investigation_status"] == "PENDING"

def test_invalid_transition():
    result = {"investigation_status": "COMPLETED"}

    with pytest.raises(ValueError):
        update_status(result, "IN_PROGRESS")

from crisp import start_investigation

def test_start_investigation():
    message = "ERROR: dependency package XYZ not found"

    result = start_investigation(message)

    assert result["category"] == "DEPENDENCY"
    assert result["investigation_status"] == "IN_PROGRESS"

from crisp import select_diagnostic_tool

def test_dependency_routing():
    tools = select_diagnostic_tool("DEPENDENCY")

    assert tools == ["check_dependencies"]

def test_unknown_routing():
    tools = select_diagnostic_tool("UNKNOWN")

    assert tools == ["human_review"]
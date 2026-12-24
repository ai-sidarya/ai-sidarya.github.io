allowed_statuses = {
"PENDING",
"IN_PROGRESS",
"COMPLETED",
"FAILED"
}

allowed_transitions = {
    "PENDING": ["IN_PROGRESS"],
    "IN_PROGRESS": ["COMPLETED", "FAILED"],
    "COMPLETED": [],
    "FAILED": []
}

tool_mapping = {
    "DEPENDENCY": ["check_dependencies"],
    "COMPILER": ["check_compiler"],
    "INFRASTRUCTURE": ["check_infrastructure"],
    "UNKNOWN": ["human_review"]
}

def check_dependencies(message: str) -> dict:
    return {
        "tool": "check_dependencies",
        "status": "COMPLETED",
        "evidence": message
    }

def check_compiler(message: str) -> dict:
    return {
        "tool": "check_compiler",
        "status": "COMPLETED",
        "evidence": message
    }

def check_infrastructure(message: str) -> dict:
    return {
        "tool": "check_infrastructure",
        "status": "COMPLETED",
        "evidence": message
    }

def human_review(message: str) -> dict:
    return {
        "tool": "human_review",
        "status": "PENDING",
        "evidence": message
    }

TOOL_REGISTRY = {
    "check_dependencies": check_dependencies,
    "check_compiler": check_compiler,
    "check_infrastructure": check_infrastructure,
    "human_review": human_review
}
def update_status(result, new_status):
    if new_status not in allowed_statuses:
        raise ValueError("Invalid investigation status")

    if result["investigation_status"] not in allowed_transitions or new_status not in allowed_transitions[result["investigation_status"]]:
        raise ValueError("Invalid status transition")

    updated_result = result.copy()
    updated_result["investigation_status"] = new_status
    return updated_result

def start_investigation(message: str) -> dict:
    category = classify_log_message(message)
    result = {
        "category": category,
        "message": message,
        "investigation_status": "PENDING"
    }
    updated_result = update_status(result, "IN_PROGRESS")
    return updated_result

def select_diagnostic_tool(category: str) -> list[str]:
    if category not in tool_mapping:
        raise ValueError("Invalid category")

    return tool_mapping.get(category, ["human_review"])

from log_classifier import classify_log_message
import json
if __name__ == "__main__":
    message = "ERROR: dependency package XYZ not found"

    category = classify_log_message(message)
    result = {
        "category": category,
        "message": message,
        "investigation_status": "PENDING"
    }

    tool = TOOL_REGISTRY["check_dependencies"]
    result = tool("ERROR: dependency package XYZ not found")
    print(json.dumps(result, indent=4))

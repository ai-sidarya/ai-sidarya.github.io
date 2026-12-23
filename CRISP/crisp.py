def update_status(result, new_status):
    allowed_statuses = {
    "PENDING",
    "IN_PROGRESS",
    "COMPLETED",
    "FAILED"
    }

    if new_status not in allowed_statuses:
        raise ValueError("Invalid investigation status")
    
    updated_result = result.copy()
    updated_result["investigation_status"] = new_status
    return updated_result

from log_classifier import classify_log_message

if __name__ == "__main__":
    message = "ERROR: dependency package XYZ not found"

    category = classify_log_message(message)
    result = {
        "category": category,
        "message": message,
        "investigation_status": "PENDING"
    }

    original = result.copy()

    updated_result = update_status(result, "BOSS")

    print(result["investigation_status"])
    print(updated_result["investigation_status"])
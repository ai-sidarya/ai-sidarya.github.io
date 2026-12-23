from log_classifier import classify_log_message
#python -m pytest -q --tb=no #run this to disable detailed assertion errors

#Test cases for classify_log_message function - START
def test_dependency_classification():
    message = "ERROR: dependency package XYZ not found"

    result = classify_log_message(message)

    assert result == "DEPENDENCY"

def test_compiler_classification():
	message = "Compilation failed due to syntax error"

	result = classify_log_message(message)

	assert result == "COMPILER"	

def test_infrastructure_classification():
	message = "Network timeout occurred while connecting to the server connection failed"

	result = classify_log_message(message)

	assert result == "INFRASTRUCTURE"	

def test_unknown_classification():
	message = "This is an unrecognized log message"

	result = classify_log_message(message)

	assert result == "UNKNOWN"

def	 test_case_insensitivity():
	message = "ERROR: Dependency package XYZ not found"

	result = classify_log_message(message)

	assert result == "DEPENDENCY"

def	test_multiple_keywords():
	message = "Compilation failed due to syntax error and network timeout"

	result = classify_log_message(message)

	assert result == "COMPILER"  # Should classify as COMPILER since it appears first in the checks

def	test_empty_message():
	message = ""

	result = classify_log_message(message)

	assert result == "UNKNOWN"

def	test_whitespace_message():
	message = "   "

	result = classify_log_message(message)

	assert result == "UNKNOWN"

def	test_special_characters():
	message = "!@#$%^&*()"

	result = classify_log_message(message)

	assert result == "UNKNOWN"

def	test_numeric_message():
	message = "1234567890"

	result = classify_log_message(message)

	assert result == "UNKNOWN"

def	test_long_message():
	message = "This is a very long log message that does not contain any of the keywords we are looking for. It should be classified as UNKNOWN."

	result = classify_log_message(message)

	assert result == "UNKNOWN"

def	test_keyword_at_end():
	message = "This log message ends with a dependency keyword: dependency"

	result = classify_log_message(message)

	assert result == "DEPENDENCY"	

def	test_keyword_at_start():
	message = "dependency This log message starts with a dependency keyword."

	result = classify_log_message(message)

	assert result == "DEPENDENCY"

def	test_keyword_in_middle():
	message = "This log message has a dependency keyword in the middle: dependency"

	result = classify_log_message(message)

	assert result == "DEPENDENCY"	

def	test_keyword_with_punctuation():
	message = "This log message has a dependency keyword with punctuation: dependency!"

	result = classify_log_message(message)

	assert result == "DEPENDENCY"

def	test_keyword_with_numbers():
	message = "This log message has a dependency keyword with numbers: dependency123"

	result = classify_log_message(message)

	assert result == "DEPENDENCY"

def test_false_positive_server():
    message = "Application server started successfully"

    result = classify_log_message(message)

    assert result == "UNKNOWN"
#Test cases for classify_log_message function - END


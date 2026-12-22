def classify_log_message(message: str) -> str:
	"""Classify a log message by matching common keywords."""
	text = message.lower()

	if any(keyword in text for keyword in ("dependency", "package", "module not found", "import error")):
		return "DEPENDENCY"
	if any(keyword in text for keyword in ("compiler", "compilation", "syntax error", "compile error")):
		return "COMPILER"
	if any(keyword in text for keyword in ("network", "timeout", "connection refused", "server unavailable", "server unreachable", "server connection failed", "connection refused", "disk full")):
		return "INFRASTRUCTURE"
	return "UNKNOWN"

def count_levels(logs):
    result = {
        "INFO": 0,
        "WARNING": 0,
        "ERROR": 0
    }

    for log in logs:
        level = log["level"]
        if level in result:
            result[level] += 1

    return result


def get_errors(logs):
    return [log for log in logs if log["level"] == "ERROR"]


def get_warnings(logs):
    return [log for log in logs if log["level"] == "WARNING"]
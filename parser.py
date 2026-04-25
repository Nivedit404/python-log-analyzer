import re

# Pattern to match log format
LOG_PATTERN = r'(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) (\w+) (.+)'

def parse_log_line(line):
    match = re.match(LOG_PATTERN, line)
    
    if match:
        return {
            "timestamp": match.group(1),
            "level": match.group(2),
            "message": match.group(3)
        }
    
    return None


def parse_log_file(file_path):
    logs = []
    
    with open(file_path, "r") as file:
        for line in file:
            parsed = parse_log_line(line.strip())
            if parsed:
                logs.append(parsed)
    
    return logs

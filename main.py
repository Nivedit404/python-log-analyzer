from parser import parse_log_file
from analyzer import count_levels, get_errors, get_warnings
from utils import print_summary, print_logs

def main():
    file_path = "sample.log"

    logs = parse_log_file(file_path)

    summary = count_levels(logs)
    errors = get_errors(logs)
    warnings = get_warnings(logs)

    print_summary(summary)
    print_logs(errors, "Errors")
    print_logs(warnings, "Warnings")


if __name__ == "__main__":
    main()
    
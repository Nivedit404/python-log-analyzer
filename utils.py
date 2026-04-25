def print_summary(summary):
    print("\n📊 Log Summary:")
    for key, value in summary.items():
        print(f"{key}: {value}")


def print_logs(logs, title):
    print(f"\n🔎 {title}:")
    for log in logs:
        print(f"{log['timestamp']} - {log['message']}")
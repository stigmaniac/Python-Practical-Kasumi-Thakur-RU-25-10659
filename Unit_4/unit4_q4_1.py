# Name: Kasumi Thakur
# Roll Number: RU-25-10659
# Unit: 4
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

from collections import Counter
from datetime import datetime
import re

LOG_FILE = "server.log"
REPORT_FILE = "report.txt"
AUDIT_FILE = "audit.txt"

def create_sample_log():
    entries = [
        ("INFO", "Server started successfully"),
        ("INFO", "User login completed"),
        ("WARNING", "High memory usage detected"),
        ("ERROR", "Database connection failed"),
        ("INFO", "Retrying database connection"),
        ("INFO", "Database connection restored"),
        ("WARNING", "Disk space is getting low"),
        ("ERROR", "File upload failed"),
        ("INFO", "User logout completed"),
        ("INFO", "Scheduled backup started"),
        ("INFO", "Scheduled backup completed"),
        ("WARNING", "Slow response from service"),
        ("ERROR", "Payment service timeout"),
        ("INFO", "Health check passed"),
        ("INFO", "New user registered"),
        ("WARNING", "Multiple login attempts detected"),
        ("ERROR", "Invalid configuration value"),
        ("INFO", "Cache cleared successfully"),
        ("INFO", "Server health check passed"),
        ("INFO", "Server stopped safely")
    ]
    with open(LOG_FILE, "w", encoding="utf-8") as file:
        for index, (level, message) in enumerate(entries):
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            file.write(f"{timestamp} {level} {message} [{index + 1}]\n")

def analyze_log():
    with open(LOG_FILE, "r", encoding="utf-8") as file:
        lines = file.readlines()

    counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    words = []
    characters = 0
    for line in lines:
        characters += len(line)
        match = re.search(r"\b(INFO|WARNING|ERROR)\b", line)
        if match:
            counts[match.group(1)] += 1
        words.extend(re.findall(r"[A-Za-z']+", line.lower()))

    common_words = Counter(words).most_common(5)
    report = [
        "SERVER LOG ANALYSIS REPORT",
        "=" * 30,
        f"Total lines: {len(lines)}",
        f"Total words: {len(words)}",
        f"Total characters: {characters}",
        f"INFO entries: {counts['INFO']}",
        f"WARNING entries: {counts['WARNING']}",
        f"ERROR entries: {counts['ERROR']}",
        "",
        "Top 5 frequent words:"
    ]
    report.extend(f"{word}: {count}" for word, count in common_words)

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write("\n".join(report))

    with open(AUDIT_FILE, "a", encoding="utf-8") as file:
        file.write(f"Analysis executed at {datetime.now().isoformat(timespec='seconds')}\n")

    print("\n".join(report))
    print(f"\nCreated {LOG_FILE}, {REPORT_FILE}, and updated {AUDIT_FILE}.")

if __name__ == "__main__":
    create_sample_log()
    analyze_log()

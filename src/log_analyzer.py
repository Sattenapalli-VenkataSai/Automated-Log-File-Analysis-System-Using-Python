from collections import defaultdict
import re
import csv

# ---------------- CONFIGURATION ----------------

# Log format options: SPACE, PIPE, COMMA
LOG_FORMAT = "SPACE"

LOG_FILE_PATH = "../logs/app.log"
TEXT_OUTPUT_PATH = "../output/summary.txt"
CSV_OUTPUT_PATH = "../output/summary.csv"

# Regex pattern to detect IP addresses
IP_PATTERN = r"\b(?:\d{1,3}\.){3}\d{1,3}\b"

# ------------------------------------------------


def parse_log_line(line):
    line = line.strip()

    if LOG_FORMAT == "SPACE":
        parts = line.split(" ", 3)
    elif LOG_FORMAT == "PIPE":
        parts = line.split("|", 3)
    elif LOG_FORMAT == "COMMA":
        parts = line.split(",", 3)
    else:
        return None, None, None

    if len(parts) < 4:
        return None, None, None

    timestamp = parts[0] + " " + parts[1]
    log_level = parts[2]
    message = parts[3]

    return timestamp, log_level, message


def analyze_logs():
    log_count = defaultdict(int)
    error_messages = defaultdict(int)
    ip_count = defaultdict(int)
    hour_error_count = defaultdict(int)

    with open(LOG_FILE_PATH, "r") as file:
        for line in file:
            timestamp, log_level, message = parse_log_line(line)

            if log_level is None:
                continue

            log_count[log_level] += 1

            # Extract hour from timestamp (HH)
            hour = timestamp.split(" ")[1][:2]

            if log_level == "ERROR":
                error_messages[message] += 1
                hour_error_count[hour] += 1

            # Extract IP address (if present)
            ip_match = re.search(IP_PATTERN, line)
            if ip_match:
                ip = ip_match.group()
                ip_count[ip] += 1

    generate_text_report(log_count, error_messages, ip_count, hour_error_count)
    generate_csv_report(log_count, error_messages, ip_count, hour_error_count)


def generate_text_report(log_count, error_messages, ip_count, hour_error_count):
    with open(TEXT_OUTPUT_PATH, "w") as report:
        report.write("LOG FILE ANALYSIS SUMMARY\n")
        report.write("=========================\n\n")

        report.write("Log Level Counts:\n")
        for level, count in log_count.items():
            report.write(f"{level}: {count}\n")

        report.write("\nFrequent Error Messages:\n")
        for msg, count in error_messages.items():
            report.write(f"{msg} - {count} times\n")

        report.write("\nIP Address Activity:\n")
        for ip, count in ip_count.items():
            report.write(f"{ip} - {count} times\n")

        report.write("\nHour-wise Error Count:\n")
        for hour, count in hour_error_count.items():
            report.write(f"{hour}:00 - {count} errors\n")

    print("Text report generated successfully.")


def generate_csv_report(log_count, error_messages, ip_count, hour_error_count):
    with open(CSV_OUTPUT_PATH, "w", newline="") as csvfile:
        writer = csv.writer(csvfile)

        writer.writerow(["Log Level", "Count"])
        for level, count in log_count.items():
            writer.writerow([level, count])

        writer.writerow([])
        writer.writerow(["Error Message", "Count"])
        for msg, count in error_messages.items():
            writer.writerow([msg, count])

        writer.writerow([])
        writer.writerow(["IP Address", "Count"])
        for ip, count in ip_count.items():
            writer.writerow([ip, count])

        writer.writerow([])
        writer.writerow(["Hour", "Error Count"])
        for hour, count in hour_error_count.items():
            writer.writerow([f"{hour}:00", count])

    print("CSV report generated successfully.")


# -------- PROGRAM STARTS HERE --------
analyze_logs()

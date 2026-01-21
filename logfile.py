import logging
from collections import Counter
import matplotlib.pyplot as plt


# -------------------------------------------------
# STEP 1: Configure Logging
# -------------------------------------------------
logging.basicConfig(
    filename="log_analyzer.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# -------------------------------------------------
# STEP 2: Read Log File
# -------------------------------------------------
def read_log_file(file_path):
    """
    Reads the server log file safely.
    """
    try:
        with open(file_path, "r") as file:
            logging.info("Log file opened successfully")
            return file.readlines()
    except FileNotFoundError:
        logging.error("Log file not found")
        print("Error: Log file not found")
        return []


# -------------------------------------------------
# STEP 3: Analyze Log Data
# -------------------------------------------------
def analyze_logs(log_lines):
    """
    Processes log entries and extracts insights.
    """
    total_requests = 0
    total_errors = 0

    error_codes = Counter()
    ip_error_count = Counter()

    for line in log_lines:
        try:
            parts = line.strip().split()

            # Expected format:
            # Date Time IP Method StatusCode
            timestamp = parts[0] + " " + parts[1]
            ip_address = parts[2]
            request_type = parts[3]
            status_code = parts[4]

            total_requests += 1

            if status_code in ["404", "500", "403"]:
                total_errors += 1
                error_codes[status_code] += 1
                ip_error_count[ip_address] += 1

        except Exception:
            logging.warning(f"Invalid log entry skipped: {line}")

    return total_requests, total_errors, error_codes, ip_error_count


# -------------------------------------------------
# STEP 4: Generate Summary Report
# -------------------------------------------------
def generate_report(total_requests, total_errors, error_codes, ip_error_count):
    """
    Displays analysis results.
    """
    print("\n========== LOG ANALYSIS REPORT ==========")
    print(f"Total Requests Processed : {total_requests}")
    print(f"Total Error Requests     : {total_errors}")

    print("\nError Code Frequency:")
    for code, count in error_codes.items():
        print(f"HTTP {code} -> {count}")

    print("\nTop 5 IP Addresses Causing Errors:")
    for ip, count in ip_error_count.most_common(5):
        print(f"{ip} -> {count}")

    print("========================================")


# -------------------------------------------------
# STEP 5: Visualize Error Distribution
# -------------------------------------------------
def visualize_errors(error_codes):
    """
    Creates a bar chart for error codes.
    """
    if not error_codes:
        print("No error data available for visualization")
        return

    codes = list(error_codes.keys())
    counts = list(error_codes.values())

    plt.bar(codes, counts)
    plt.xlabel("HTTP Error Codes")
    plt.ylabel("Frequency")
    plt.title("HTTP Error Code Distribution")
    plt.show()


# -------------------------------------------------
# STEP 6: Main Function (Execution Flow)
# -------------------------------------------------
def main():
    log_file_path = "server.log"

    logging.info("Log Analyzer started")

    log_lines = read_log_file(log_file_path)

    total_requests, total_errors, error_codes, ip_error_count = analyze_logs(log_lines)

    generate_report(total_requests, total_errors, error_codes, ip_error_count)

    visualize_errors(error_codes)

    logging.info("Log Analyzer completed successfully")


# -------------------------------------------------
# STEP 7: Program Entry Point
# -------------------------------------------------
if __name__ == "__main__":
    main()

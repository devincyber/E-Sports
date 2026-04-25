import datetime
import os

LOG_FILE = os.path.join(os.path.dirname(__file__), "..", "Bin", "system_logs.txt")


def log(message, source, level="INFO"):
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{timestamp}] [{level}] [{source}]: {message}\n"

    with open(LOG_FILE, "a") as f:
        f.write(entry)

    print(entry.strip())
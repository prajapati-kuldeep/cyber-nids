import csv
import os
from datetime import datetime
import config

LOG_FILE = "data/logs.csv"

ip_offence_count = {}


def initialize_csv():
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["timestamp", "ip_address", "offence", "blacklisted"])


def log_event(ip, offence):
    initialize_csv()

    # Count offences
    if ip not in ip_offence_count:
        ip_offence_count[ip] = 0

    ip_offence_count[ip] += 1

    blacklisted = "yes" if ip_offence_count[ip] >= config.BLACKLIST_THRESHOLD else "no"

    with open(LOG_FILE, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            ip,
            offence,
            blacklisted
        ])

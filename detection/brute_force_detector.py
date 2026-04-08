from collections import defaultdict
from datetime import timedelta
import config

ip_attempts = defaultdict(list)


def detect_brute_force(ip, timestamp):
    ip_attempts[ip].append(timestamp)

    # Keep only recent attempts
    ip_attempts[ip] = [
        t for t in ip_attempts[ip]
        if timestamp - t <= timedelta(seconds=config.BRUTE_FORCE_TIME_WINDOW)
    ]

    return len(ip_attempts[ip]) >= config.BRUTE_FORCE_THRESHOLD

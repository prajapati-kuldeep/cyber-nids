from collections import defaultdict
from datetime import timedelta
import config

ip_port_history = defaultdict(list)


def detect_port_scan(ip, port, timestamp):
    ip_port_history[ip].append((port, timestamp))

    # Keep only recent entries
    ip_port_history[ip] = [
        (p, t) for p, t in ip_port_history[ip]
        if timestamp - t <= timedelta(seconds=config.PORT_SCAN_TIME_WINDOW)
    ]

    unique_ports = {p for p, _ in ip_port_history[ip]}

    return len(unique_ports) >= config.PORT_SCAN_THRESHOLD

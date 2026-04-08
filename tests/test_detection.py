from detection.port_scan_detector import detect_port_scan
from datetime import datetime


def test_port_scan():
    ip = "192.168.1.1"
    timestamp = datetime.now()

    results = []
    for port in range(1, 15):
        result = detect_port_scan(ip, port, timestamp)
        results.append(result)

    assert any(results), "Port scan not detected"

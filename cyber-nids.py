from capture.packet_sniffer import start_sniffing
from detection.port_scan_detector import detect_port_scan
from detection.brute_force_detector import detect_brute_force
from utils.logger import log_event
from utils.alert import show_alert


def process_packet(packet_data):
    ip = packet_data["ip"]
    port = packet_data["port"]
    timestamp = packet_data["timestamp"]

    # Run detection logic
    if detect_port_scan(ip, port, timestamp):
        show_alert(ip, "Port Scan")
        log_event(ip, "port_scan")

    if detect_brute_force(ip, timestamp):
        show_alert(ip, "Brute Force")
        log_event(ip, "brute_force")


if __name__ == "__main__":
    print("Starting Cyber NIDS...")
    start_sniffing(process_packet)

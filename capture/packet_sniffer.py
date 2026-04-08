from scapy.all import sniff
from datetime import datetime


def process_packet(packet, callback):
    try:
        if packet.haslayer("IP"):
            ip = packet["IP"].src
            port = packet.sport if hasattr(packet, "sport") else 0

            packet_data = {
                "ip": ip,
                "port": port,
                "timestamp": datetime.now()
            }

            callback(packet_data)

    except Exception:
        pass


def start_sniffing(callback):
    sniff(prn=lambda pkt: process_packet(pkt, callback), store=False)

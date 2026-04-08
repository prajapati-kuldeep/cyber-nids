# Cyber NIDS – Network Intrusion Detection System

## Project Overview
Cyber NIDS is a lightweight Network Intrusion Detection System (NIDS) built in Python.
It monitors network packets in real-time, detects common attack patterns like port scans and brute force attempts, logs them to a structured CSV file, and issues console alerts.

This project is modular, scalable, and ready for extension with advanced analytics or ML in the future.

## Features
- Packet Capture: Uses scapy to capture live network packets.
- Port Scan Detection: Flags IPs attempting to access multiple ports within a short time.
- Brute Force Detection: Flags repeated connection attempts from the same IP.
- Structured Logging: All events are recorded in data/logs.csv with:
    * Timestamp
    * IP Address
    * Offence Type (port_scan or brute_force)
    * Blacklisted status (yes / no)
- Console Alerts: Immediate warnings for detected attacks.
- CSV Storage: Automatically generated; ready for analysis or dashboards.

## Project Structure
```
cyber_nids/
│
├── cyber-nids.py            ← Main controller
├── config.py                ← Thresholds and settings
├── requirements.txt         ← Dependencies
│
├── capture/
│   └── packet_sniffer.py    ← Captures network packets
│
├── detection/
│   ├── port_scan_detector.py
│   └── brute_force_detector.py
│
├── utils/
│   ├── logger.py            ← Writes events to CSV
│   └── alert.py             ← Console alerts
│
├── data/
│   └── logs.csv             ← Automatically generated logs
│
└── tests/
    └── test_detection.py    ← Basic test for detection logic
```
## Installation
Clone the repository:
```bash
git clone https://github.com/prajapati-kuldeep/cyber-nids.git
cd cyber_nids
```

Install dependencies:
```bash
pip install -r requirements.txt
```

Requires Python 3.8+

## Configuration

All thresholds are defined in `config.py`:

| Setting                     | Description                                      | Default |
|-------------------------------|------------------------------------------------|---------|
| `PORT_SCAN_THRESHOLD`        | Max unique ports before flagging port scan     | 10      |
| `PORT_SCAN_TIME_WINDOW`      | Time window in seconds for port scan detection| 5       |
| `BRUTE_FORCE_THRESHOLD`      | Max repeated attempts before brute force flag | 5       |
| `BRUTE_FORCE_TIME_WINDOW`    | Time window in seconds for brute force check  | 10      |
| `BLACKLIST_THRESHOLD`        | Offence count before IP is marked blacklisted | 3       |


## Usage

Run the system:

```bash
python cyber-nids.py
```


## Workflow:

1. Packets are captured via packet_sniffer.py.
2. Each packet is analyzed by detection modules.
3. If an attack is detected:
    - An alert is printed on the console
    - Event is logged in data/logs.csv
    - IP is marked blacklisted if repeated offences occur

#### CSV Log Example
|timestamp	|ip_address	|offence	|blacklisted|
|-----------------------|---------------|-----------|----|
|2026-04-07 14:32:10	|192.168.1.5	|port_scan	|yes|
|2026-04-07 14:33:02	|192.168.1.8	|brute_force	|no|


## Testing

A simple test is included in `tests/test_detection.py`:

```bash
python -m unittest tests/test_detection.py
```

This verifies the port scan detection logic.

## Future Enhancements
- Real-time dashboard with live graphs
- Machine Learning anomaly detection
- Integration with firewall for automatic blocking
- Additional attack detection modules (e.g., DDoS, ARP spoofing)


## License

MIT License – free for academic and professional use.

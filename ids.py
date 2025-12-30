# Simple Intrusion Detection Tool
# Created by Malati

def detect_intrusion():
    suspicious_ips = ["192.168.1.100", "10.0.0.5"]
    log = []

    # Simulated incoming connections
    incoming = ["192.168.1.10", "192.168.1.100", "172.16.0.2"]

    for ip in incoming:
        if ip in suspicious_ips:
            log.append(f"ALERT: Suspicious activity detected from {ip}")
        else:
            log.append(f"Connection from {ip} is safe")

    return log

if __name__ == "__main__":
    results = detect_intrusion()
    for entry in results:
        print(entry)

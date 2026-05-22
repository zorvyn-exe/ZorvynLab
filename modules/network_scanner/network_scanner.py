import socket
import ipaddress
from core import utils

class NetworkScanner:
    """
    Simple Network Scanner for LAN or IP ranges.
    Logs events using core/utils.py to integrate with the dashboard.
    """

    def __init__(self, targets):
        """
        targets: List of IPs or IP ranges (strings)
        Example: ["192.168.1.1", "192.168.1.10-192.168.1.20"]
        """
        self.targets = self._expand_targets(targets)
        self.open_ports = {}

    def _expand_targets(self, targets):
        expanded = []
        for t in targets:
            if "-" in t:
                # Range expansion
                start_ip, end_ip = t.split("-")
                start_int = int(ipaddress.IPv4Address(start_ip.strip()))
                end_int = int(ipaddress.IPv4Address(end_ip.strip()))
                for i in range(start_int, end_int + 1):
                    expanded.append(str(ipaddress.IPv4Address(i)))
            else:
                expanded.append(t.strip())
        return expanded

    def scan_ports(self, ports=[22, 80, 443, 3389]):
        """
        Scan each target IP for the given ports.
        Logs THREAT events for open ports.
        """
        utils.log_info(f"NetworkScanner: Starting scan on {len(self.targets)} targets")
        for ip in self.targets:
            self.open_ports[ip] = []
            for port in ports:
                try:
                    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                    sock.settimeout(0.5)
                    result = sock.connect_ex((ip, port))
                    sock.close()
                    if result == 0:
                        self.open_ports[ip].append(port)
                        # Log a network alert for dashboard metrics
                        utils.log_info(f"ALERT: Open port {port} found on {ip}")
                except Exception as e:
                    utils.log_error(f"Error scanning {ip}:{port} -> {e}")
        utils.log_info("NetworkScanner: Scan complete")
        return self.open_ports

# -------------------------
# Example usage
# -------------------------
if __name__ == "__main__":
    scanner = NetworkScanner(["127.0.0.1", "192.168.1.1-192.168.1.5"])
    results = scanner.scan_ports()
    for ip, ports in results.items():
        print(f"{ip}: {ports}")

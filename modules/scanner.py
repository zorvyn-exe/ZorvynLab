from flask import Blueprint, jsonify
from core import utils
import socket

scanner_bp = Blueprint('scanner', __name__, url_prefix='/scanner')

def simple_scan(targets, ports=[22,80,443,3389]):
    results = {}
    utils.log_info(f"NetworkScanner: Starting scan on {len(targets)} targets")
    for ip in targets:
        results[ip] = []
        for port in ports:
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(0.5)
                result = sock.connect_ex((ip, port))
                sock.close()
                if result == 0:
                    results[ip].append(port)
                    utils.log_info(f"ALERT: Open port {port} found on {ip}")
            except Exception as e:
                utils.log_error(f"Error scanning {ip}:{port} -> {e}")
    utils.log_info("NetworkScanner: Scan complete")
    return results

@scanner_bp.route('/', methods=['GET'])
def run_scan():
    # Example target; replace with config/inputs as needed
    targets = ["127.0.0.1"]
    try:
        scan_results = simple_scan(targets)
        return jsonify({
            "status": "Scan Completed",
            "results": scan_results
        })
    except Exception as e:
        utils.log_error(f"Network scan failed: {e}")
        return jsonify({"status":"Scan Failed","results":{}}), 500

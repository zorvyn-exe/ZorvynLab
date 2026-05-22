from flask import Blueprint, render_template
from scapy.all import ARP, Ether, srp

bp = Blueprint('network_scanner', __name__, template_folder='templates')

@bp.route('/')
def scan_network():
    result = []
    try:
        ip_range = "192.168.1.0/24"
        arp = ARP(pdst=ip_range)
        ether = Ether(dst="ff:ff:ff:ff:ff:ff")
        packet = ether/arp
        ans, _ = srp(packet, timeout=2, verbose=False)
        for _, rcv in ans:
            result.append({'ip': rcv.psrc, 'mac': rcv.hwsrc})
    except Exception as e:
        result = str(e)
    return render_template('modules/network_scanner.html', result=result)

from flask import Blueprint, render_template
from scapy.all import sniff, Dot11

bp = Blueprint('wlan_monitor', __name__, template_folder='templates')

@bp.route('/')
def monitor_wlan():
    networks = []
    def packet_handler(pkt):
        if pkt.haslayer(Dot11):
            ssid = pkt.info.decode() if pkt.info else 'Hidden'
            if ssid not in networks:
                networks.append(ssid)
    sniff(iface='wlan0', prn=packet_handler, timeout=5)
    return render_template('modules/wlan_monitor.html', networks=networks)

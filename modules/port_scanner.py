from flask import Blueprint, request, render_template
import socket

bp = Blueprint('port_scanner', __name__, template_folder='templates')

@bp.route('/', methods=['GET','POST'])
def scan_ports():
    results = []
    if request.method == 'POST':
        host = request.form.get('host','')
        ports = [21,22,80,443]
        for port in ports:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.5)
            try:
                sock.connect((host, port))
                results.append(f"{port} open")
            except:
                results.append(f"{port} closed")
            sock.close()
    return render_template('modules/port_scanner.html', results=results)

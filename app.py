from flask import Flask, render_template, request, jsonify
import os
import socket
import re

app = Flask(__name__)
app.config['TEMPLATES_AUTO_RELOAD'] = True
app.jinja_env.auto_reload = True

@app.route('/')
def dashboard():
    modules_path = os.path.join(app.template_folder, 'modules')
    if not os.path.exists(modules_path):
        os.makedirs(modules_path)
    module_files = [f[:-5] for f in os.listdir(modules_path) if f.endswith('.html')]
    return render_template('index.html', module_files=module_files)

@app.route('/modules/<module_name>')
def modules(module_name):
    return render_template(f'modules/{module_name}.html')

def do_port_scan(host, ports):
    open_ports = []
    for port in ports:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.5)
            if sock.connect_ex((host, port)) == 0:
                open_ports.append(port)
            sock.close()
        except:
            pass
    return open_ports

@app.route('/api/network-scan', methods=['POST'])
def network_scan_api():
    data = request.get_json()
    host = data.get('host', '127.0.0.1').strip()
    port_input = data.get('ports', '22,80,443,3389,8080,21,23,3306')
    try:
        ports = [int(p.strip()) for p in port_input.split(',') if p.strip().isdigit()]
    except:
        ports = [22, 80, 443, 3389]
    if not host:
        return jsonify({'error': 'Host required'}), 400
    try:
        socket.gethostbyname(host)
    except:
        return jsonify({'error': 'Invalid host'}), 400
    open_ports = do_port_scan(host, ports)
    return jsonify({
        'host': host,
        'scanned': len(ports),
        'open': open_ports,
        'closed': len(ports) - len(open_ports)
    })

@app.route('/api/threat-logs', methods=['GET'])
def threat_logs_api():
    logs = []
    log_files = ['/var/log/apache2/access.log', '/var/log/apache2/error.log', '/var/log/boot.log']
    for log_path in log_files:
        try:
            with open(log_path, 'r') as f:
                lines = f.readlines()[-100:]
                for line in lines:
                    if re.search(r"error|fail|warn|denied|invalid|attack|refused|GET|POST|started|stopped|installed|removed|connected", line, re.I):
                        logs.append({
                            'source': os.path.basename(log_path),
                            'message': line.strip()
                        })
        except Exception as e:
            logs.append({'source': os.path.basename(log_path), 'message': str(e)})
    return jsonify({'logs': logs[-50:], 'total': len(logs)})


@app.route('/api/vuln-check', methods=['POST'])
def vuln_check_api():
    import requests as req
    data = request.get_json()
    url = data.get('url', '').strip()
    payload = data.get('payload', '')
    target = url.rstrip('/') + payload
    try:
        r = req.get(target, timeout=3, verify=False, allow_redirects=True)
        code = r.status_code
        vulnerable = code in [200, 301, 302, 403]
        return jsonify({'status': 'VULNERABLE' if vulnerable else 'SAFE', 'code': code})
    except:
        return jsonify({'status': 'SAFE', 'code': 'ERR'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

from flask import Blueprint, render_template
import os, re

bp = Blueprint('threat_dashboard', __name__, template_folder='templates')

@bp.route('/')
def view_logs():
    logs = []
    log_path = '/var/log/syslog'  # Example log path
    try:
        with open(log_path,'r') as f:
            for line in f.readlines()[-50:]:
                if re.search(r'error|fail|alert', line, re.I):
                    logs.append(line.strip())
    except Exception as e:
        logs.append(str(e))
    return render_template('modules/threat_dashboard.html', logs=logs)

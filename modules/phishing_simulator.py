from flask import Blueprint, request, render_template
from flask_mail import Mail, Message
import os

bp = Blueprint('phishing_simulator', __name__, template_folder='templates')

mail = Mail()

@bp.route('/', methods=['GET', 'POST'])
def simulate_phishing():
    msg_status = ''
    if request.method == 'POST':
        template = request.form.get('template','')
        target = request.form.get('target','')
        try:
            msg_status = f"Phishing email to {target} ready (SMTP config required)"
        except Exception as e:
            msg_status = str(e)
    return render_template('modules/phishing_simulator.html', msg_status=msg_status)

from flask import Blueprint, render_template
import psutil

bp = Blueprint('dos_detector', __name__, template_folder='templates')

@bp.route('/')
def detect_dos():
    net = psutil.net_io_counters(pernic=False)
    return render_template('modules/dos_detector.html', sent=net.bytes_sent, recv=net.bytes_recv)

from flask import Blueprint, request, jsonify, render_template
from zxcvbn import zxcvbn

bp = Blueprint('password_analyzer', __name__, template_folder='templates')

@bp.route('/', methods=['GET', 'POST'])
def analyze_password():
    if request.method == 'POST':
        password = request.form.get('password','')
        result = zxcvbn(password)
        return jsonify(result)
    return render_template('modules/password_analyzer.html')

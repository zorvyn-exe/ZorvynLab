from flask import Blueprint, request, render_template
import re, requests

bp = Blueprint('sqli_validator', __name__, template_folder='templates')

@bp.route('/', methods=['GET','POST'])
def validate_sqli():
    result = ''
    if request.method == 'POST':
        url = request.form.get('url','')
        payload = "' OR '1'='1"
        try:
            r = requests.get(url + payload)
            if re.search(r'error|sql', r.text, re.I):
                result = "Potential SQLi detected"
            else:
                result = "No SQLi detected"
        except Exception as e:
            result = str(e)
    return render_template('modules/sqli_validator.html', result=result)

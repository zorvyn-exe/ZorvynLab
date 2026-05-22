from flask import Blueprint, request, render_template

bp = Blueprint('caesar_decoder', __name__, template_folder='templates')

@bp.route('/', methods=['GET','POST'])
def decode_caesar():
    result = ''
    if request.method == 'POST':
        text = request.form.get('text','')
        shift = int(request.form.get('shift','0'))
        result = ''.join([chr((ord(c)-65-shift)%26 + 65) if c.isupper() else
                          chr((ord(c)-97-shift)%26 + 97) if c.islower() else c for c in text])
    return render_template('modules/caesar_decoder.html', result=result)

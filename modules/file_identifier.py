from flask import Blueprint, request, render_template
import magic

bp = Blueprint('file_identifier', __name__, template_folder='templates')

@bp.route('/', methods=['GET', 'POST'])
def identify_file():
    result = ''
    if request.method == 'POST':
        f = request.files.get('file')
        if f:
            mime = magic.Magic(mime=True)
            result = mime.from_buffer(f.read())
    return render_template('modules/file_identifier.html', result=result)

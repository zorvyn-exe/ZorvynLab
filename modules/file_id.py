from flask import Blueprint, request, jsonify
import os
import imghdr
import mimetypes
from core import utils

file_id_bp = Blueprint('file_id', __name__, url_prefix='/file_id')
UPLOAD_FOLDER = os.path.join(os.getcwd(), "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@file_id_bp.route('/', methods=['POST'])
def identify_file():
    if 'file' not in request.files:
        return jsonify({"status":"No file uploaded"}), 400
    f = request.files['file']
    filename = f.filename
    filepath = os.path.join(UPLOAD_FOLDER, filename)
    f.save(filepath)

    # Detect type
    detected_type = None
    try:
        if imghdr.what(filepath):
            detected_type = imghdr.what(filepath)
        else:
            detected_type, _ = mimetypes.guess_type(filepath)
            if detected_type:
                detected_type = detected_type.split("/")[1]
            else:
                detected_type = "unknown"
    except Exception as e:
        utils.log_error(f"File type detection failed: {e}")
        detected_type = "unknown"

    ext = filename.split('.')[-1].lower() if '.' in filename else 'none'
    if detected_type != ext:
        utils.log_warn(f"ALERT: File extension mismatch {filename} -> Detected: {detected_type}")
    else:
        utils.log_info(f"File {filename} correctly identified as {detected_type}")

    return jsonify({
        "filename": filename,
        "uploaded_extension": ext,
        "detected_type": detected_type
    })

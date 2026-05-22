from flask import Blueprint, request, jsonify
import random
from core import utils

phishing_bp = Blueprint('phishing', __name__, url_prefix='/phishing')

@phishing_bp.route('/', methods=['POST'])
def simulate_phishing():
    try:
        data = request.json
        targets = data.get("targets", [])
        template = data.get("template", "Default phishing template")

        if not targets:
            return jsonify({"status": "No targets provided"}), 400

        results = {}
        for t in targets:
            success = random.choice([True, True, False])
            results[t] = "Delivered" if success else "Failed"
            utils.log_warn(f"THREAT: Simulated phishing to {t} using template '{template}' -> {'Delivered' if success else 'Failed'}")

        return jsonify({
            "status": "Simulation Completed",
            "template": template,
            "results": results
        })

    except Exception as e:
        utils.log_error(f"Phishing simulation failed: {e}")
        return jsonify({"status":"Simulation Failed","error":str(e)}), 500

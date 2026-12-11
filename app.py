from math import isfinite

from flask import Flask, jsonify, render_template, request

from logic import calculate_total_score

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Expected a JSON object"}), 400

    transcript = data.get('transcript')
    if not isinstance(transcript, str) or not transcript.strip():
        return jsonify({"error": "No transcript provided"}), 400

    duration = data.get('duration')
    try:
        if isinstance(duration, bool):
            raise ValueError
        duration = float(duration)
    except (TypeError, ValueError, OverflowError):
        return jsonify({"error": "Duration must be a positive, finite number"}), 400

    if not isfinite(duration) or duration <= 0:
        return jsonify({"error": "Duration must be a positive, finite number"}), 400

    try:
        return jsonify(calculate_total_score(transcript, duration))
    except Exception:
        app.logger.exception("Transcript analysis failed")
        return jsonify({"error": "Internal server error"}), 500


if __name__ == '__main__':
    app.run()


from flask import Flask, jsonify

app = Flask(__name__)

# Simulated platform version
CURRENT_VERSION = "1.1.0"

# Simulated release status
RELEASE_STATUS = "ready"


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "release-validation-platform"
    }), 200


@app.route("/version")
def version():
    return jsonify({
        "version": CURRENT_VERSION
    }), 200


@app.route("/release")
def release():
    return jsonify({
        "version": CURRENT_VERSION,
        "release_status": RELEASE_STATUS
    }), 200


if __name__ == "__main__":
    app.run(debug=True)

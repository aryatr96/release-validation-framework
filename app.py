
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
@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>Platform Release Validation</title>
        </head>
        <body>
            <h1>Platform Release Validation Framework</h1>
            <p>Application status: Running</p>
            <h2>API Endpoints</h2>
            <ul>
                <li><a href="/health">Health Check</a></li>
                <li><a href="/version">Version</a></li>
                <li><a href="/release">Release Status</a></li>
            </ul>
        </body>
    </html>
    """, 200    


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


from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>DevOps Student Portal</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: #eef2f7;
                text-align: center;
                padding: 80px 20px;
            }
            .container {
                background: white;
                max-width: 600px;
                margin: auto;
                padding: 40px;
                border-radius: 12px;
            }
            h1 { color: #2563eb; }
            p { color: #475569; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>DevOps Student Portal</h1>
            <p>Welcome to our DevOps project!</p>
            <p>Application is running successfully.</p>
            <p>Built using Python and Flask.</p>
        </div>
    </body>
    </html>
    """

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "DevOps Student Portal"
    }), 200

@app.route("/api/info")
def info():
    return jsonify({
        "project": "DevOps Student Portal",
        "framework": "Flask",
        "language": "Python",
        "version": "1.0"
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

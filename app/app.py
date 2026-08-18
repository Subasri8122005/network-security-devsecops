from flask import Flask
import socket

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>Network Security Project</title>
        </head>
        <body>
            <h1>Network Security DevSecOps Project</h1>
            <p>Application is running successfully!</p>
            <p>Security scanning will be integrated into the CI/CD pipeline.</p>
        </body>
    </html>
    """

@app.route("/health")
def health():
    return {
        "status": "UP",
        "hostname": socket.gethostname()
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
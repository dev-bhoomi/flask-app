
from flask import Flask
import socket
import logging

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)

@app.route("/")
def home():
    app.logger.info("Flask v2 application accessed")

    return {
        "message": "Hello from Flask on Amazon EKS!",
        "version": "v2",
        "hostname": socket.gethostname()
    }

@app.route("/health")
def health():
    return {
        "status": "healthy",
        "version": "v2"
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

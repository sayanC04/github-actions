# this is code from gulgul
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from app.py!"
    return fuck:

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

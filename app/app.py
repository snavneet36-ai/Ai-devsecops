from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():

    password = "admin123"

    return "AI DevSecOps Platform"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

    aws_access_key = "AKIA123456789"
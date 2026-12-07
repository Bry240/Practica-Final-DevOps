from flask import Flask

app = Flask(__name__)


def mensaje():
    return "Hola Mundo"


@app.route("/")
def inicio():
    return mensaje()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
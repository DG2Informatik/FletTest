from flask import Flask

app = Flask(__name__)


@app.route("/")
def index() -> str:
    return "<h1>Hallo vom P-Seminar!</h1><p>Meine erste eigene Seite.</p>"


if __name__ == "__main__":
    app.run(debug=True)
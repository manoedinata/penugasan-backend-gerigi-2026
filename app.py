from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def index():
    return "Hello, World!"


@app.route("/gugus/<nrp>")
def cek_gugus(nrp: int):
    # TODO: Tambah cek ke database
    return nrp


if __name__ == "__main__":
    app.run(debug=True)

from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = (
    "mysql+pymysql://root:secure_root_password@127.0.0.1:3307/backend_gugus"
)

db = SQLAlchemy(app)
migrate = Migrate(app, db)  # Menggunakan Flask-Migrate yang berbasis Alembic


class Peserta(db.Model):
    nrp = db.Column(db.String(20), primary_key=True)
    nama = db.Column(db.String(100), nullable=False)
    gugus = db.Column(db.String(50), nullable=False)
    region = db.Column(db.String(50), nullable=False)


@app.route("/")
def index():
    return "Hello, World!"


@app.route("/gugus")
def list_gugus():
    peserta_list = db.session.query(Peserta).all()

    data = []
    for peserta in peserta_list:
        data.append(
            {
                "nrp": peserta.nrp,
                "nama": peserta.nama,
                "gugus": peserta.gugus,
                "region": peserta.region,
            }
        )

    return data


@app.route("/gugus/<nrp>")
def cek_gugus(nrp: str):
    if not nrp or nrp.strip() == "":
        return {"error": "NRP tidak boleh kosong"}, 400
    if not nrp.isdigit():
        return {"error": "NRP harus berupa angka"}, 400

    peserta = db.session.query(Peserta).filter_by(nrp=nrp).first()
    if peserta:
        return {
            "nrp": peserta.nrp,
            "nama": peserta.nama,
            "gugus": peserta.gugus,
            "region": peserta.region,
        }

    return {"error": "Peserta tidak ditemukan"}, 404


if __name__ == "__main__":
    app.run(debug=True)

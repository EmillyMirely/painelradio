from flask import Flask, render_template, request

from dados import faixas
from radio import minutos_restantes
from radio import registrar


app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
registrar []
def painel():
    aviso = None
    minutos = minutos_restantes(faixas)

    if request.method == "POST":
        request.form("codigo")
        aviso = "pendente"

    return render_template("painel.html", faixas=faixas, minutos=minutos, aviso=aviso)

if __name__ == "__main__":
    app.run(debug=True)

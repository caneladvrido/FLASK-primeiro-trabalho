from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    lista = [
        "Artifice",
        "Barbaro",
        "Guerreiro",
        "Mago",
        "Ladino",
        "Monge",
        "Paladino",
        "Clérigo",
        "Feiticeiro"
    ]
    return render_template("home.html", nome_classe = "Clérigo", classes = lista)


@app.route("/Raca")
def Raca():
    return render_template("Raca.html")

@app.route("/Artifice")
def Classe1():
    return render_template("Artifice.html", nome_classe = "Artífice")

@app.route("/Barbaro")
def Classe2():
    return render_template("Barbaro.html")

@app.route("/Guerreiro")
def Classe3():
    return render_template("Guerreiro.html")

@app.route("/Mago")
def Classe4():
    return render_template("Mago.html")

@app.route("/Ladino")
def Classe5():
    return render_template("Ladino.html")

@app.route("/Monge")
def Classe6():
    return render_template("Monge.html")

@app.route("/Paladino")
def Classe7():
    return render_template("Paladino.html")

@app.route("/Clerigo")
def Classe8():
    return render_template("Clerigo.html")

@app.route("/Feiticeiro")
def Classe9():
    return render_template("Feiticeiro.html")

app.run()
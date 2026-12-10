
from flask import Blueprint, render_template

# Criando um grupo de rotas
main = Blueprint("main", __name__)


# Página inicial
@main.route("/")
def index():
    return render_template("index.html")


# Página de login
@main.route("/login")
def login():
    return render_template("login.html")


# Página de cadastro
@main.route("/cadastro")
def cadastro():
    return render_template("cadastro.html")


# Dashboard
@main.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


# Área do bebê
@main.route("/bebe")
def bebe():
    return render_template("bebe.html")


# Calendário
@main.route("/calendario")
def calendario():
    return render_template("calendario.html")


# Carteira de saúde da mãe
@main.route("/carteira-mae")
def carteira_mae():
    return render_template("carteira_mae.html")


# Carteira de saúde do bebê
@main.route("/carteira-bebe")
def carteira_bebe():
    return render_template("carteira_bebe.html")

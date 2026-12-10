from app import create_app

# Criando a aplicação
app = create_app()


# Iniciando o servidor
if __name__ == "__main__":
    app.run(debug=True)
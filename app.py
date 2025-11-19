from flask import Flask, render_template, request
import psycopg2
from psycopg2 import OperationalError

app = Flask(__name__)

def criar_conexao_postgres(username, password, host, port, database):
    """
    Tenta estabelecer uma conexão com o banco de dados PostgreSQL
    """
    try:
        # Tentativa de conexão com os parâmetros fornecidos
        connection = psycopg2.connect(
            user=username,
            password=password,
            host=host,
            port=port,
            database=database
        )
        print("Conexão com PostgreSQL bem-sucedida!")
        return connection
        
    except OperationalError as e:
        print(f"Erro na conexão com PostgreSQL: {e}")
        return None

@app.route('/')
def index():
    """Rota principal que exibe o formulário de teste de conexão"""
    return render_template('teste_conexao.html')

@app.route('/testar_conexao', methods=['GET', 'POST'])
def testar_conexao():
    """
    Rota para testar a conexão com PostgreSQL
    """
    mensagem = None
    status = None
    
    if request.method == 'POST':
        # Captura os dados do formulário
        username = request.form['username']
        password = request.form['password']
        host = request.form['host']
        port = request.form['port']
        database = request.form['database']
        
        print(f"Tentando conectar com: {username}@{host}:{port}/{database}")
        
        # Tenta estabelecer a conexão
        conexao = criar_conexao_postgres(username, password, host, port, database)
        
        if conexao:
            # Conexão bem-sucedida - fecha a conexão e define mensagem
            conexao.close()
            mensagem = "✅ Conexão estabelecida com sucesso!"
            status = "sucesso"
        else:
            # Conexão falhou - define mensagem de erro
            mensagem = "❌ Falha na conexão. Verifique as credenciais e tente novamente."
            status = "erro"
    
    return render_template('teste_conexao.html', mensagem=mensagem, status=status)

if __name__ == '__main__':
    app.run(debug=True)


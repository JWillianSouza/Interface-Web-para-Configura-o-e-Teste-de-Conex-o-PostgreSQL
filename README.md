# Interface Web para Configuração e Teste de Conexão PostgreSQL

## Descrição do Projeto
Este projeto consiste em uma aplicação web desenvolvida com Flask que permite testar conexões com bancos de dados PostgreSQL através de uma interface. A aplicação coleta credenciais via formulário HTML e valida a conectividade em tempo real.

## Objetivos
- Criar uma interface web para configuração de conexões PostgreSQL
- Remover credenciais hardcoded do código fonte
- Validar conectividade com feedback visual imediato
- Praticar integração entre frontend (HTML/CSS) e backend (Python/Flask)

## Preparação do Ambiente

### 1. Instalação das Dependências
```bash
# Criar ambiente virtual (opcional, mas recomendado)
python -m venv venv
venv\Scripts\activate  

# Instalar pacotes necessários
pip install flask psycopg2-binary

# Função de conecção

def criar_conexao_postgres(username, password, host, port, database):
    """
    Tenta conectar ao PostgreSQL com parâmetros fornecidos
    
    Parâmetros:
    - username: usuário do banco
    - password: senha do banco  
    - host: servidor (localhost)
    - port: porta (5433 para PostgreSQL 18)
    - database: nome do banco
    
    Retorno: objeto conexão (sucesso) ou None (falha)
    """
    try:
        connection = psycopg2.connect(
            user=username, password=password,
            host=host, port=port, database=database
        )
        return connection
    except OperationalError:
        return None

# Rota Flask
@app.route('/testar_conexao', methods=['POST'])
def testar_conexao():
    # Captura dados do formulário
    username = request.form['username']
    password = request.form['password'] 
    host = request.form['host']
    port = request.form['port']
    database = request.form['database']
    
    # Testa conexão
    conexao = criar_conexao_postgres(username, password, host, port, database)
    
    if conexao:
        conexao.close()  # Fecha conexão imediatamente
        return "✅ Conexão estabelecida com sucesso!"
    else:
        return "❌ Falha na conexão. Verifique as credenciais."

# Configuração PostgreSQL 18
IMPORTANTE: PostgreSQL 18 usa porta 5433 (não 5432)

-- Criar banco para testes
CREATE DATABASE teste_conexao_web;

-- Verificar porta
SELECT name, setting FROM pg_settings WHERE name = 'port';

# Configuração para Teste

Host: localhost
Porta: 5433
Banco: teste_conexao_web  
Usuário: postgres
Senha: [sua_senha_do_pgadmin]

# Execução
python app.py
# Acesse: http://127.0.0.1:5000

# Git
git init
git add .
git commit -m "Interface web para teste de conexão PostgreSQL"
git remote add origin <url>
git push -u origin main

# Funcionalidades

Formulário HTML com 5 campos essenciais
Validação em tempo real
Feedback visual de sucesso/erro
Tratamento seguro de credenciais
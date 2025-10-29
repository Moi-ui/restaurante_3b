from flask import Flask, render_template, request, redirect, url_for, session, g
from urllib.parse import quote_plus
from functools import wraps
from werkzeug.security import generate_password_hash, check_password_hash
import psycopg2
import psycopg2.extras
import os


app = Flask(__name__)
app.config['SECRET_KEY'] = 'uma_chave_muito_secreta'

DB_USER = 'postgres'
DB_PASSWORD = 'wcc@2023'
DB_HOST = 'localhost'
DB_NAME = 'restaurante_3b'
DB_PORT = '5432'

ENCODED_DB_PASSWORD = quote_plus(DB_PASSWORD)

app.config['DATABASE_URL'] = f"postgresql://{DB_USER}:{ENCODED_DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

def get_db():
    if 'db' not in g:
        g.db = psycopg2.connect(
            user = DB_USER,
            password = DB_PASSWORD,
            host = DB_HOST,
            port = DB_PORT,
            dbname = DB_NAME
        )
    return g.db

@app.route('/')
def home():
    if 'usuario_id' in session:
        return redirect(url_for('cadastro_produto'))
    return redirect(url_for('autenticacao'))

@app.route('/autenticacao', methods=['GET', 'POST'])
def autenticacao():
    if request.method == 'POST':
        email = request.form['email']
        senha = request.form['senha']
        usuario = query_db('SELECT * FROM usuarios WHERE email = %s', (email,), one=True)
        if usuario and check_password_hash(usuario['senha'], senha):
            session['usuario_id'] = usuario['id']
            session['usuario_nome'] = usuario['nome']
            return redirect(url_for('cadastro_produto'))
        else:
            return render_template('login.html', erro='E-mail ou senha inválidos')
    return render_template('login.html')

@app.route('/cadastro_usuario', methods=['GET', 'POST'])
def cadastro_usuario():
    if request.method == 'POST':
        nome = request.form.get('nome')
        email = request.form.get('email')
        senha = request.form.get('senha')
        cpf = request.form.get('cpf')
        cargo = request.form.get('cargo')
        
        usuario_existente = query_db('SELECT id FROM usuarios WHERE email = %s', (email,), one=True)
        
        if usuario_existente:
            return render_template('cadastro.html', erro='E-mail já cadastrado')
        
        senha_hash = generate_password_hash(senha, method='pbkdf2:sha256')
        execute_db('INSERT INTO usuarios (nome, email, senha, cpf, cargo) VALUES (%s, %s, %s, %s, %s)', (nome, email, senha_hash, cpf, cargo))
        return redirect(url_for('autenticacao'))
    return render_template('cadastro.html')

@app.route('/logout')
def logout():
    session.pop('usuario_id', None)
    session.pop('usuario_nome', None)
    return redirect(url_for('autenticacao'))

@app.route('/cadastro_produto', methods=['GET', 'POST'])
@login_required
def cadastro_produto():
    if request.method == 'POST':

        nome = request.form.get('nome')
        descricao = request.form.get('descricao')
        codigo = request.form.get('codigo') or None
        quantidade = float(request.form.get('quantidade') or 0)
        unidade = request.form.get('unidade')
        preco = float(request.form.get('preco') or 0)
        quantidade_minima = float(request.form.get('estoque_minimo') or 0)
        quantidade_maxima = float(request.form.get('estoque_maximo') or 0) if request.form.get('estoque_maximo') else None
        categoria = request.form.get('categoria')
        local_armazenamento = request.form.get('local_armazenamento')
        temperatura = request.form.get('temperatura') or None
        data_fabricacao = request.form.get('data_fabricacao') or None
        data_validade = request.form.get('data_validade') or None
        prazo_minimo = request.form.get('prazo_minimo') or None
        fornecedor = request.form.get('fornecedor') or None
        lote = request.form.get('lote') or None
        observacoes = request.form.get('observacoes') or None
if __name__ == '__main__':
    app.run(debug=True)
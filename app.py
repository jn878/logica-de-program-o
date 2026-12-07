from flask import Flask, render_template

app = Flask(__name__)

# Rota da Página Inicial
@app.route('/')
def home():
    return render_template('index.html')

# Rota da Segunda Página
@app.route('/sobre')
def sobre():
    return render_template('sobre.html')

if __name__ == '__main__':
    app.run(debug=True)

from flask import Flask, render_template
import webbrowser

# Cria o app Flask
app = Flask(__name__)

# Rota principal (página inicial)
@app.route('/')
def home():
    return render_template('index.html')  # carrega templates/index.html

# Inicia o servidor
if __name__ == '__main__':
    # Abre o site automaticamente no navegador
    app.run(host='192.168.15.5', port=5000, debug=True)
    webbrowser.open('http://192.168.15.5:5000')
    app.run(debug=True)


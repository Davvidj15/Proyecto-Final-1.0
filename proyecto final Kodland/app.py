from flask import Flask, render_template


app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/contenidos')
def contenidos():
    return render_template('contenidos.html')


@app.route('/nosotros')
def nosotros():
    return render_template('nosotros.html')


@app.route('/formulario')
def formulario():
    return render_template('formulario.html')


if __name__ == '__main__':
    app.run(debug=True)

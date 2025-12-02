from flask import
app = Flask(__name__)
@app.route('/')

def examen():
    return 'EXAMEN TP DCKR !!!'
if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)
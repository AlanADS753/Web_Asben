from flask import Flask, render_template, request, jsonify
from database import Database  
import os

app = Flask(__name__)
db = Database()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/cadastrar', methods=['POST'])
def cadastrar():
    try:
       
        nome = request.form.get('nome')
        cpf = request.form.get('cpf')
        data_nasc = request.form.get('data_nasc')
        
     
        foto = request.files.get('foto')
        caminho_temp = None

        if foto:
          
            caminho_temp = os.path.join("uploads", foto.filename)
            if not os.path.exists("uploads"):
                os.makedirs("uploads")
            foto.save(caminho_temp)

     
        sucesso, mensagem = db.cadastrar_com_foto(nome, cpf, data_nasc, caminho_temp)

        
        if caminho_temp and os.path.exists(caminho_temp):
            os.remove(caminho_temp)

        if sucesso:
            return jsonify({"status": "sucesso", "mensagem": mensagem}), 200
        else:
            return jsonify({"status": "erro", "mensagem": mensagem}), 400

    except Exception as e:
        return jsonify({"status": "erro", "mensagem": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
#SECTION - Bibliotecas
from flask import Flask, render_template, request, send_file
import easyocr
from translate import Translator
import webview
#NOTE - Usamos o comando pip install Flask
#NOTE - usamos o comando pip install easyocr
#NOTE - usamos o comando pip install Translate
#NOTE - Usamos o comando pip install pyinstaller
#NOTE - Usamos o comando pip install pywebview
import os
import sys
import io
#!SECTION

#SECTION - Indexador
if getattr (sys, 'frozen', False):
    template_folder = os.path.join(sys._MEIPASS,'templates')
    static_folder = os.path.join(sys._MEIPASS,'static')
    app = Flask(__name__, template_folder=template_folder, static_folder=static_folder)

else:
    app = Flask(__name__)#!SECTION

#SECTION - Rota Index
@app.route('/')
def index():
    return render_template('index.html')#!SECTION

#SECTION - Rota Extrator
@app.route('/textoExtraido', methods = ['POST'])
def texto_extraido():
    if 'imagem' not in request.files:
        return 'Nenhuma imagem enviada', 400
    imagem = request.files['imagem']
    if imagem.filename == '':
        return 'Nenhuma imagem selecionada', 400
    reader = easyocr.Reader(['en','pt'], gpu=False)
    result = reader.readtext(imagem.read())
    texto_extraido = ' '.join([res[1] for res in result])
    return render_template('extracao.html',texto=texto_extraido)#!SECTION

#SECTION - Rota Tradutor
@app.route('/traducao', methods = ['POST'])
def traduzir():
    tradutor = Translator(to_lang='pt')
    if request.method == 'POST':
        texto = request.form.get('texto','')
        texto_traduzido = tradutor.translate(texto)
        return render_template('extracao.html',texto=texto_traduzido)
    return render_template('extracao.html',texto='')#!SECTION

#SECTION - Rota Baixador
@app.route('/exportar', methods = ['POST'])
def exportar():
    if request.method == 'POST': 
        texto = request.form.get('texto','')
        arquivo_buffer = io.BytesIO(texto.encode('utf-8'))
        return send_file(
            arquivo_buffer,
            mimetype='text/plain',
            as_attachment=True,
            download_name='texto_extraido.txt',
        )
    return render_template('exportar_sucesso.html')#!SECTION

#SECTION - Runner
if __name__ == '__main__':
    window = webview.create_window(
        title="Tradutor OCR",
        url=app,
        width=1080,
        height=920,
    )#!SECTION

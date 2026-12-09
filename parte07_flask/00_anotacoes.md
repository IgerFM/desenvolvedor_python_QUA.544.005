#SECTION - Anotações 26/11/17

#NOTE - O flask roda por meio do navegador

#NOTE - O flask é um mini framework web, que diferente do jango, é melhor pra projetos pequenos

#NOTE - O jango é mais usado que o flask e ele é o proximo modulo

#NOTE - Projetos de banco de dados tendem a ser de media complexidade, o que pode faz ele funcionare melhor com o jango, pois a escala do projeto pode aumentar muito.

#NOTE - O jango faz tudo que o flask faz, porém a nivel industrial

#NOTE - A partir de agora, abandonaremos o main.py e utilizaremos o app.py

#NOTE - O projeto flask deve seguir uma extrutura pré determinada que sera feita no app.py

#NOTE - A rota encaminha o endereço de um caminho pro navegador

#NOTE - O nivel de dificuldade do flask é bem baixo de comparado com o jango

#NOTE - Todo programas apartir de agora devem criar uma venve e importar o flask

#NOTE - Na parte 02 vamos apender a fazer o Back-end reconhecer o Front-end

#NOTE - TODOS os arquivos html deve ser guardadas em uma pasta com nome "templates", isso sendo em projetos Flask, Jango e pelo que ouvi, Java

#NOTE - A pasta "templates" deve ter APENAS arquivos HTML dentro dela, NADA MAIS!!!

#NOTE - HTML = HyperText Markup Language

#NOTE - O jinja é um codigo PYTHON executado pelo html

#NOTE - ctrl + ; gera comentarios no vs code

#SECTION - 26/11/18

#NOTE - Apatir de hoje sera a primeira vez que faremos uma aplicação completa

#NOTE - Faremos 6 projetos

#NOTE - Todos estes 6 projetos serão feitos em repositorios novos (um para cada)

#NOTE - Hoje utilizaremos o bootstrap

#NOTE - Faltam 3 coisas, o repositorio do sistema, a implementação do sistema e o icone do site

#NOTE - Este aplicativo tem que estar fora do repositorio pois so assim ele rodara o deploy

#NOTE - Faremos o deploy por meio do git hub

#NOTE - Usaremos o [render.com](https://render.com/)

#NOTE - Para fazer o deploy em todas a hospoedagens devemos ter a biblioteca "gunicorn" instalando pelo comando "pip install gunicorn"

#NOTE - Dentro do render, rodamos o codigo de inicialização (gunicorn app:app) onde o app: é o nome do "app.py"

#SECTION - 26/11/23

#NOTE - É bem provavel do professor começar jango sexta feira

#NOTE - No gitergeist usaremos mais de 1 biblioteca

#NOTE - O gitergeist não utilizara o deploy pois além do fato dele ser é pesado demais para o render, ele tambem sera um programa que rodara em desktop

#NOTE - Neste programa criamos a pasta fonts e css

#NOTE - A pasta fonts iremos colocar fontes para as letras do nosso programa

#NOTE - O comando NPM serve para baixar o bootstrap

#NOTE - O concorrente do bootstrap é o tailwind

#SECTION - 26/11/25

#NOTE - Não geramos o requirements ainda pois devemos ter mais 2 bibliotecas, sendo intaladas por "pip install pywebview pyinstaller"

#NOTE - No caso de agora que temos interface grafica, para gerar o .exe utilizando o app.py utilizamos o o comando:

#ANCHOR - pyinstaller --onefile --noconsole --name "Gitergeist v2.0" --icon "092.ico" --add-data "templates;templates" --add-data "static;static" app.py

#NOTE - Agora no tradutor ocr, o codigo base do bootstrap não rodara dentro do index.html

#NOTE - Agora iremos trabalhar com a modularização, onde criamos as partes fixas do site dentro do "base.html", sendo essas as

#ANCHOR - O comando "shift" + "alt" + "f" faz com que as quebras de linha sejam feitas em um codigo que esta todo bagunçado

#SECTION - 26/11/26

#NOTE - o "https://pythoninstitute.org/" tem um certificado de extrema confiabilidade

#NOTE - Teserract é uma otima biblioteca de OCR

#SECTION - 26/12/07

#NOTE - O Django não roda desktop pois não funciona com pywebview

#NOTE - Usar o Flask para projetos desktop pode ser considerado uma "gambiarra"

#NOTE - Um otimo substituto prara o flask no quesito de projeto desktop, é o Flat

#NOTE - O "flask" no quesito de projetos desktop que vem padrão do python, é a tkinter

#ANCHOR - Ele tem alguns comandos, como o "Tk" para criar uma janela, o "Entry" cria uma caixa de texto e a "button" como o nome diz, cria um botão

#NOTE - Doc string é o nome dos comentarios que ficam entre:

#ANCHOR - """ Isto """

#NOTE - ou seja, é um comentario de varias linhas

#NOTE - Para desabilitar as pedidos de accesso administrativo para o python, devemos 'deixar' a pasta do programa com acesso admninistrativo na variavel do ambiente do sistema

#NOTE - È o equivalente ao uso administrativo do linux | Faz a IDE interpretar o python

#ANCHOR - chmod + x (Configura a permissão do python no linux)

#ANCHOR - @/usr/nin/env python

#NOTE - @!/usr/bin/env python3 (instala um python expecifico no linux)

#NOTE - Quando chamamos uma variavel como "None", é para evitar um possivel conflito com um valor que talvez existisse antes

#SECTION - 26/12/07

#NOTE - Pesquisar sobre execução direta e depuração interativa

#SECTION - 26/12/09

#NOTE - Caso o python não reconheça o "python.exe" da .venv, devemos apagar a .venv e recriar ela
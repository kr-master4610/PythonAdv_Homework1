from flask import Flask

app = Flask(__name__)

# Задание: корневой URL (/)
@app.route('/')
def index():
    return "Hello, Flask!"

#  маршрут с именем (/user/<name>)
@app.route('/user/<name>')
def greet_user(name):
    return f"Привет, {name}! Добро пожаловать во Flask-приложение."

if __name__ == '__main__':

    app.run(debug=True)
from flask import Flask, render_template

# Создаем приложение Flask
app = Flask(__name__)

# Создаем главную страницу
@app.route('/')
def home():
    return render_template('index.html')

# Запускаем приложение
if __name__ == '__main__':
    app.run(debug=True)
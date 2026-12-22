from flask import Flask
import datetime


app = Flask(__name__)


@app.route('/')
def hello():
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"<h1>Hello DevOps!</h1><p>Текущее время сервера: {now}</p>"


if __name__ == '__main__':
    # Запускаем сервер на порту 5000
    app.run(host='0.0.0.0', port=5000)

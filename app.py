from flask import Flask
from flask_sqlalchemy import SQLAlchemy
# import models

app = Flask(__name__)
app.config('SQLALCHEMY_DATABASE_URI') == 'sqlite:///meu_banco.db'
app.config('SQLALCHEMY_TRACK_MODIFICATIONS') == False

db = SQLAlchemy(app)

if __name__ == '__main__':
    app.run(debug=True)

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

# Extensiones globales
db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = "login"  # Redirige a esta vista si no está logueado

def create_app():
    app = Flask(__name__)

    # Configuración básica
    app.config['SECRET_KEY'] = 'Cafeteria12345.-@'  # cambia esta clave por algo más fuerte
    app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql+psycopg://postgres:Mundo451.@localhost:5432/cafeteria_universitaria'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Inicializar extensiones
    db.init_app(app)
    login_manager.init_app(app)

    # Importar modelos para que se registren en SQLAlchemy
    from raiz_proyecto.app import models

    return app

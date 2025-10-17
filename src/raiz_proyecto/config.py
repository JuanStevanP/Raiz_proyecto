import os

class Config:
    # Clave secreta para sesiones y CSRF
    SECRET_KEY = os.environ.get('SECRET_KEY', 'clave_super_segura_para_desarrollo')

    # Configuración de conexión a PostgreSQL
    SQLALCHEMY_DATABASE_URI = (
        'postgresql+psycopg://postgres:Mundo451.@localhost:5432/cafeteria_universitaria'
    )

    # Requerido por Flask-SQLAlchemy para evitar advertencias
    SQLALCHEMY_TRACK_MODIFICATIONS = False

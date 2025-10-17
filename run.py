from src.raiz_proyecto import create_app, db

app = create_app()

if __name__ == '__main__':
    with app.app_context():
        # Esto creará las tablas cuando definamos los modelos
        db.create_all()

    app.run(debug=True)

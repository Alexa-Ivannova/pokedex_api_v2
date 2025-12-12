# DEPENDENCIAS EXTERNAS
from flask import Flask, jsonify
from .config import config

# IMPORTACION DE INICIALIZACION DE LA DB
from . import db, migrate

# RUTAS
from .routes.main_routes import main_routes

def create_app():
    app = Flask(__name__)
    app.config.from_object(config)

    # Registrar rutas con blueprint
    app.register_blueprint(main_routes)

    # Inicializar db y migración
    db.init_app(app)
    migrate.init_app(app,db)

    # Ruta para validar que al app funciona
    @app.get("/health")
    def health():
        return jsonify({
            "status": 200,
            "message": "ok"
        }),200

    return app

if __name__ == "__main__":
    app = create_app()
    app.run()
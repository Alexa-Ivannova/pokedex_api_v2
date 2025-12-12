from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate


# Instanciar DB app, dentro de una variable
db = SQLAlchemy()

# Instanciar la migración 
migrate = Migrate()
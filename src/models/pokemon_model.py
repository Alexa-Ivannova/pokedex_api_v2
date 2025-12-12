from src import db 

class Pokemon(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(25), nullable=False)
    level = db.Column(db.Integer, nullable=False)
    type_id = db.Column(db.Integer, db.ForeignKey("types.id"), nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.now(), nullable=False)
    updated_at = db.Column(db.DateTime, default=db.func.now(), onupdate=db.func.now(), nullable=False)
    deleted_at = db.Column(db.DateTime, default=None)


    # RELACIONES
    types = db.relationship("Types", backref=db.backref("pokemon", lazy=True))

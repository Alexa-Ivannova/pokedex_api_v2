from src import db

class Captures(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    trainer_id = db.Column(db.String(50), db.ForeignKey("trainers.id"), nullable=False)
    pokemon_id = db.Column(db.Integer, db.ForeignKey("pokemon.id"), nullable=False)
    capturated_at = db.Column(db.DateTime, default=db.func.now(), nullable=False)
    updated_at = db.Column(db.DateTime, default=db.func.now(), onupdate=db.func.now(), nullable=False)
    deleted_at = db.Column(db.DateTime, default=None)


    # RELACIONES
    trainers = db.relationship("Trainers", backref=db.backref("captures", lazy=True))
    pokemon = db.relationship("Pokemon", backref=db.backref("captures", lazy=True))
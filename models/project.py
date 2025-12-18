from app import db

class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(150))
    status = db.Column(db.String(50))
    percentual = db.Column(db.Integer)
    gerente_id = db.Column(db.Integer, db.ForeignKey('user.id'))

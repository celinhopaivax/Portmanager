from app import db

class Finance(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    projeto_id = db.Column(db.Integer, db.ForeignKey('project.id'))
    fornecedor = db.Column(db.String(150))
    valor = db.Column(db.Float)

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Item(db.Model):
    __tablename__ = "items"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.String(500))
    quantity = db.Column(db.Integer, default=1, nullable=False)

    def __repr__(self):
        return f"<Item {self.id} {self.name}>"

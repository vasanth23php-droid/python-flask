from db import db

class StoreModel(db.Model):
    __tablename__ = "stores"
    
    id = db.Column(db.Integer, primary_key=True)
    store_name = db.Column(db.String(100), unique=True, nullable=True)
    items = db.relationship("ItemModel", back_populates="store", lazy="dynamic")
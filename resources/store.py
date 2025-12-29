from flask_smorest import abort, Blueprint
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from flask import request
from db import db
from flask.views import MethodView
from models.store import StoreModel
from schemas import ItemSchema, StoreSchema
from flask_jwt_extended import jwt_required
bip =  Blueprint("Store",__name__,description="Operation of the Store")

@bip.route("/store")
class Createstore(MethodView):
    
    @jwt_required()
    @bip.arguments(StoreSchema)
    @bip.response(201, StoreSchema)
    def post(self,stored_data):
        store = StoreModel(**stored_data)
        db.session.add(store)
        db.session.commit()
        return store
    
    @jwt_required()
    @bip.response(200,StoreSchema(many=True))
    def get(self):
        return StoreModel.query.all()

@bip.route("/store/<string:store_id>")
class Store(MethodView):
    
    @jwt_required()
    @bip.response(200, StoreSchema)
    def get(self, store_id):
        store = StoreModel.query.get_or_404(store_id)
        return store
    
    @jwt_required()
    @bip.arguments(StoreSchema)
    @bip.response(201,StoreSchema)
    def put(self, store_item , store_id):
        store = StoreModel.query.get(store_id)
        if store:
            store.store_name = store_item["store_name"]
        else:
            store = StoreModel(id=store_id,**store_item)
        db.session.add(store)
        db.session.commit()
        return store
    
    @jwt_required()
    def delete(self, store_id):
        store = StoreModel.query.get_or_404(store_id)
        db.session.delete(store)
        db.session.commit()
        return {"Message":"Store Delete Successfully"}
    
        
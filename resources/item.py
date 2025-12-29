import uuid
from flask_smorest import abort, Blueprint
from flask import request
from flask.views import MethodView
from schemas import ItemSchema, StoreSchema

bip = Blueprint("Items",__name__,description="Operation of the Items")

@bip.route("/item/<string:item_id>")
class Item(MethodView):
    def get(self, item_id):
        try:
            return items[item_id]
        except KeyError:
            abort(404,Message="Item Not Found")
    def delete(self, item_id):
        try:
            del items[item_id]
            return {"Message" : "Successfully delete the item"}
        except KeyError:
            return KeyError
    def put(self, item_id):
        request_data = request.get_json()
        if item_id in items:
            item = {**request_data, "id" : item_id}
            items[item_id] = item
            return {"Items" : list(items.values())},200
        else:
            abort(404,message={"items id not available"})
    def post(self):
        request_data = request.get_json()
        if store_id in stores:
            item_id = uuid.uuid4().hex
            item = {**request_data, "id" : item_id}
            items[item_id] = item
            return items, 201
        else: 
            abort(404, message="Stores not found")
            

from flask_smorest import abort,Blueprint
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from flask import request
from db import db
from flask.views import MethodView
from models.user import UserModel
from schemas import UserSchema
from passlib.hash import pbkdf2_sha256
from flask_jwt_extended import create_access_token

bip = Blueprint("User",__name__,description="Opertion of the Users")

@bip.route("/userregister")
class create_user(MethodView):

    @bip.arguments(UserSchema)
    @bip.response(201, UserSchema)
    def post(self, user_data):
        if UserModel.query.filter(UserModel.username == user_data["username"]).first():
            abort(409, message ="A user with that username already exists")
        
        user = UserModel(
            username = user_data["username"],
            password = pbkdf2_sha256.hash(user_data["password"])
        )
        db.session.add(user)
        db.session.commit()
        
        return {"message" : "User Created successfully"}, 201

@bip.route("/user/<int:user_id>")
class getUser(MethodView):
    
    @bip.response(201, UserSchema)
    def get(self, user_id):
        user = UserModel.query.get_or_404(user_id)
        return user

@bip.route("/login")
class userlog(MethodView):
    
    @bip.arguments(UserSchema)
    def post(self, user_data):
        user = UserModel.query.filter(UserModel.username == user_data["username"]).first()
        if user and pbkdf2_sha256.verify(user_data["password"],user.password):
            access_token = create_access_token(identity=user.id)
            return {"access_token": access_token}
        
        abort(401, message="Invalid Credentials")
        

# User routes
from flask import Blueprint, request, jsonify
from services.user_service import *

user_bp = Blueprint('user_bp', __name__)

@user_bp.route('/users', methods=['GET'])
def get_all():
    return get_all_users()

@user_bp.route('/user/<int:user_id>', methods=['GET'])
def get_one(user_id):
    return get_user(user_id)

@user_bp.route('/users', methods=['POST'])
def create():
    return create_user(request.get_json())

@user_bp.route('/user/<int:user_id>', methods=['PUT'])
def update(user_id):
    return update_user(user_id, request.get_json())

@user_bp.route('/user/<int:user_id>', methods=['DELETE'])
def delete(user_id):
    return delete_user(user_id)

@user_bp.route('/search', methods=['GET'])
def search():
    name = request.args.get('name')
    return search_users(name)

@user_bp.route('/login', methods=['POST'])
def login_route():
    return login_user(request.get_json())

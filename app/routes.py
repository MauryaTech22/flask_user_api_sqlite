from flask import Blueprint, jsonify, request, make_response
from .models import User
from . import db

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    return jsonify({'message': 'Flask User API (SQLite) running'}), 200

@bp.route('/users', methods=['GET'])
def list_users():
    users = User.query.order_by(User.id).all()
    return jsonify([u.to_dict() for u in users]), 200

@bp.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    return jsonify(user.to_dict()), 200

@bp.route('/users', methods=['POST'])
def create_user():
    if not request.is_json:
        return jsonify({'error': 'Request must be JSON'}), 400
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    if not name or not email:
        return jsonify({'error': 'Missing "name" or "email" in payload'}), 400
    if User.query.filter_by(email=email).first():
        return jsonify({'error': 'Email already exists'}), 400
    user = User(name=name, email=email)
    db.session.add(user)
    db.session.commit()
    return jsonify(user.to_dict()), 201

@bp.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    if not request.is_json:
        return jsonify({'error': 'Request must be JSON'}), 400
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    if name:
        user.name = name
    if email:
        other = User.query.filter(User.email == email, User.id != user_id).first()
        if other:
            return jsonify({'error': 'Email already exists'}), 400
        user.email = email
    db.session.commit()
    return jsonify(user.to_dict()), 200

@bp.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({'error': 'User not found'}), 404
    db.session.delete(user)
    db.session.commit()
    return '', 204

@bp.route('/reset', methods=['POST'])
def reset_users():
    from .models import User
    db.session.query(User).delete()
    db.session.commit()
    return jsonify({'message': 'All users deleted'}), 200

@bp.errorhandler(404)
def not_found(e):
    return make_response(jsonify({'error': 'Not found'}), 404)

from flask import Blueprint, request, jsonify
from app.services import card_service

card_bp = Blueprint('cards', __name__)

@card_bp.route('/cards', methods=['GET'])
def get_cards():
    """Get all cards or cards by customer ID"""
    try:
        cust_id = request.args.get('cust_id', type=int)
        if cust_id:
            cards = card_service.get_cards_by_customer(cust_id)
        else:
            cards = card_service.get_all_cards()
        return jsonify(cards), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@card_bp.route('/cards/<string:card_number>', methods=['GET'])
def get_card(card_number):
    """Get card by number"""
    try:
        card = card_service.get_card_by_number(card_number)
        if card:
            return jsonify(card), 200
        return jsonify({'error': 'Card not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@card_bp.route('/cards', methods=['POST'])
def create_card():
    """Create a new card"""
    try:
        data = request.get_json()
        
        # Validation
        required_fields = ['card_number', 'cust_id', 'card_type', 'max_limit']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        card = card_service.create_card(data)
        return jsonify(card), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@card_bp.route('/cards/<string:card_number>', methods=['PUT'])
def update_card(card_number):
    """Update card information"""
    try:
        data = request.get_json()
        card = card_service.update_card(card_number, data)
        if card:
            return jsonify(card), 200
        return jsonify({'error': 'Card not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@card_bp.route('/cards/<string:card_number>', methods=['DELETE'])
def delete_card(card_number):
    """Delete a card"""
    try:
        success = card_service.delete_card(card_number)
        if success:
            return jsonify({'message': 'Card deleted successfully'}), 200
        return jsonify({'error': 'Card not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500
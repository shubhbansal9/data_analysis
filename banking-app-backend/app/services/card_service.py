from app import db
from app.models import Card
from app.utils.mock_data import mock_db
import os

USE_DATABASE = os.getenv('USE_DATABASE', 'False').lower() == 'true'

def get_all_cards():
    """Get all cards"""
    if USE_DATABASE:
        cards = Card.query.all()
        return [card.to_dict() for card in cards]
    else:
        return mock_db.cards

def get_cards_by_customer(cust_id):
    """Get all cards for a specific customer"""
    if USE_DATABASE:
        cards = Card.query.filter_by(cust_id=cust_id).all()
        return [card.to_dict() for card in cards]
    else:
        return [card for card in mock_db.cards if card['cust_id'] == cust_id]

def get_card_by_number(card_number):
    """Get card by number"""
    if USE_DATABASE:
        card = Card.query.get(card_number)
        return card.to_dict() if card else None
    else:
        card = next((c for c in mock_db.cards if c['card_number'] == card_number), None)
        return card

def create_card(data):
    """Create a new card"""
    if USE_DATABASE:
        card = Card(
            card_number=data['card_number'],
            cust_id=data['cust_id'],
            card_type=data['card_type'],
            max_limit=data['max_limit']
        )
        db.session.add(card)
        db.session.commit()
        return card.to_dict()
    else:
        new_card = {
            'card_number': data['card_number'],
            'cust_id': data['cust_id'],
            'card_type': data['card_type'],
            'max_limit': data['max_limit']
        }
        mock_db.cards.append(new_card)
        return new_card

def update_card(card_number, data):
    """Update card information"""
    if USE_DATABASE:
        card = Card.query.get(card_number)
        if not card:
            return None
        
        card.card_type = data.get('card_type', card.card_type)
        card.max_limit = data.get('max_limit', card.max_limit)
        
        db.session.commit()
        return card.to_dict()
    else:
        card = next((c for c in mock_db.cards if c['card_number'] == card_number), None)
        if card:
            card.update({
                'card_type': data.get('card_type', card['card_type']),
                'max_limit': data.get('max_limit', card['max_limit'])
            })
        return card

def delete_card(card_number):
    """Delete a card"""
    if USE_DATABASE:
        card = Card.query.get(card_number)
        if not card:
            return False
        db.session.delete(card)
        db.session.commit()
        return True
    else:
        card = next((c for c in mock_db.cards if c['card_number'] == card_number), None)
        if card:
            mock_db.cards.remove(card)
            return True
        return False
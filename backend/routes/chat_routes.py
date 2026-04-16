from flask import Blueprint, request, jsonify
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from controllers.chat_controller import send_message
from database.storage import load_messages

chat_bp = Blueprint('chat', __name__)

@chat_bp.route('/chat', methods=['POST'])
def post_message():
    data = request.get_json()
    if not data or 'message' not in data:
        return jsonify({'error': 'Mensagem vazia'}), 400
    
    try:
        response = send_message(data['message'])
        return jsonify({'response': response})
    except ValueError as e:
        return jsonify({'error': str(e)}), 400

@chat_bp.route('/chat', methods=['GET'])
def get_history():
    messages = load_messages()
    return jsonify(messages)
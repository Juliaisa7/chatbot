import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from models.message import Message
from database.storage import load_messages, save_messages
from datetime import datetime

def get_bot_response(message):
    msg = message.lower()
    if 'oi' in msg or 'ola' in msg:
        return 'Olá! Como posso ajudar?'
    elif 'erro' in msg:
        return 'Tente reiniciar ou verificar sua conexão.'
    elif 'ajuda' in msg:
        return 'Estou aqui para ajudar! O que você precisa?'
    elif 'tchau' in msg or 'adeus' in msg:
        return 'Até logo!'
    else:
        return 'Desculpe, não entendi. Pode reformular?'

def send_message(message):
    if not message:
        raise ValueError('Mensagem vazia')
    
    timestamp = datetime.now().isoformat()
    
    messages = load_messages()
    messages.append({
        'type': 'user',
        'message': message,
        'timestamp': timestamp
    })
    
    bot_response = get_bot_response(message)
    messages.append({
        'type': 'bot',
        'message': bot_response,
        'timestamp': datetime.now().isoformat()
    })
    
    save_messages(messages)
    
    return bot_response
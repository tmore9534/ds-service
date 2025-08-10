from flask import Flask
from flask import request, jsonify
from app.service.MessageService import MessageService

app = Flask(__name__)
app.config.from_pyfile('config.py')

messageService = MessageService()

@app.route('/v1/ds/message', methods=['POST'])
def handle_message():
    message = request.json.get('message')
    result = messageService.processMessage(message)
    if result:
        return jsonify(result), 200
    else:
        return jsonify({"error": "Not a bank SMS"}), 400


from flask import Flask, render_template, request
from flask_socketio import SocketIO, emit

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!'
socketio = SocketIO(app)

users = {}

@app.route('/')
def index():
    return render_template('chat.html')

@socketio.on('join')
def handle_join(data):
    username = data['username']
    users[request.sid] = username
    emit('message', {'msg': f'{username} has joined the chat.'}, broadcast=True)

@socketio.on('message')
def handle_message(data):
    username = users.get(request.sid, "Anonymous")
    message = f"{username}: {data['msg']}"
    emit('message', {'msg': message}, broadcast=True)

@socketio.on('disconnect')
def handle_disconnect():
    username = users.get(request.sid, "Anonymous")
    emit('message', {'msg': f'{username} has left the chat.'}, broadcast=True)
    users.pop(request.sid, None)

if __name__ == '__main__':
    socketio.run(app, debug=True)

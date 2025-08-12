import socketio
import eventlet

sio = socketio.Server(cors_allowed_origins="*")
app = socketio.WSGIApp(sio)

@sio.event
def connect(sid, environ):
    print(sid, 'connected')

@sio.event
def disconnect(sid):
    print(sid, 'disconnected')

@sio.event
def deposit_amount(sid, data):
    print('Accpeted deposit request from client', sid)
    with open('data.txt', 'w') as f:
        f.write(data['amount'])
    sio.emit('deposit_s', f'Deposition of ${data['amount']} was successful - The Sleepy Developer.', to=sid)

if __name__ == "__main__":
    eventlet.wsgi.server(eventlet.listen(("0.0.0.0", 5000)), app)
import socketio

sio = socketio.Client()

@sio.event
def connect():
    print("Connected to server!")

@sio.event
def disconnect():
    print("Disconnected from server!")

@sio.event
def print_something(data):
    print(data["data"])

@sio.event
def deposit_s(message):
    print(message)

sio.connect("http://localhost:5000")

sio.emit('deposit_amount', {'amount':input('Enter the amount you wanna deposit : ')})


sio.wait()

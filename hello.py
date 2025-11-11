from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def hello_world():
    data = {"messages": "hello"}
    return jsonify(data)
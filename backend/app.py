from flask import Flask
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/')
def hello():
    return {"message": "Todo List API"}

# TODO: Implement todo endpoints
# GET /todos - get all todos
# POST /todos - create new todo
# PUT /todos/<id> - update todo
# DELETE /todos/<id> - delete todo

if __name__ == '__main__':
    app.run(debug=True)
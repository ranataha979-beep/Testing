from flask import Flask, render_template, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')


# GET: Basic API status
@app.route('/api/status', methods=['GET'])
def status():
    return jsonify({
        "status": "taha",
        "version": "1.0.0",
        "port": 8080
    })


# GET: Company information
@app.route('/api/company', methods=['GET'])
def company():
    return jsonify({
        "name": "ABC Technologies",
        "location": "Gujranwala, Pakistan",
        "employees": 50,
        "founded": 2020
    })


# GET: List of products
@app.route('/api/products', methods=['GET'])
def products():
    return jsonify({
        "products": [
            {"id": 1, "name": "Laptop", "price": 1000},
            {"id": 2, "name": "Mouse", "price": 20},
            {"id": 3, "name": "Keyboard", "price": 50}
        ]
    })


# GET: User information
@app.route('/api/user', methods=['GET'])
def user():
    return jsonify({
        "id": 101,
        "name": "John Doe",
        "email": "john@example.com"
    })


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)

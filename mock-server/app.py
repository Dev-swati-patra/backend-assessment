import json
from flask import Flask, request, jsonify

app = Flask(__name__)

# Load mock data
try:
    with open('data/customers.json', 'r') as f:
        customers = json.load(f)
except Exception as e:
    print(f"Error loading customers.json: {e}")
    customers = []

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"}), 200

@app.route('/api/customers', methods=['GET'])
def get_customers():
    page = request.args.get('page', default=1, type=int)
    limit = request.args.get('limit', default=10, type=int)
    
    start = (page - 1) * limit
    end = start + limit
    
    paged_data = customers[start:end]
    
    return jsonify({
        "data": paged_data,
        "total": len(customers),
        "page": page,
        "limit": limit
    }), 200

@app.route('/api/customers/<string:customer_id>', methods=['GET'])
def get_customer(customer_id):
    customer = next((c for c in customers if c['customer_id'] == customer_id), None)
    if customer:
        return jsonify(customer), 200
    return jsonify({"error": "Customer not found"}), 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

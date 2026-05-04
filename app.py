from flask import Flask, jsonify, request
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes so frontend can access the API

# Helper function to load resources from JSON file
def load_resources():
    file_path = os.path.join(os.path.dirname(__file__), 'resources.json')
    try:
        with open(file_path, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []

# Helper function to apply query filters (category, price, type, etc.)
def apply_filters(resources, args):
    filtered = resources
    
    # Filter by category if provided
    category = args.get('category')
    if category:
        filtered = [r for r in filtered if r.get('category', '').lower() == category.lower()]
        
    # Filter by price if provided
    price = args.get('price')
    if price:
        filtered = [r for r in filtered if r.get('price', '').lower() == price.lower()]
        
    # Filter by type if provided
    resource_type = args.get('type')
    if resource_type:
        filtered = [r for r in filtered if r.get('type', '').lower() == resource_type.lower()]
        
    return filtered

@app.route('/api/resources', methods=['GET'])
def get_all_resources():
    resources = load_resources()
    # Apply any query parameters (e.g. ?category=web&price=free)
    filtered_resources = apply_filters(resources, request.args)
    return jsonify(filtered_resources)

@app.route('/api/tools', methods=['GET'])
def get_tools():
    resources = load_resources()
    # First filter by type = tool
    tools = [r for r in resources if r.get('type') == 'tool']
    # Then apply any additional query parameters
    filtered_tools = apply_filters(tools, request.args)
    return jsonify(filtered_tools)

@app.route('/api/courses', methods=['GET'])
def get_courses():
    resources = load_resources()
    courses = [r for r in resources if r.get('type') == 'course']
    filtered_courses = apply_filters(courses, request.args)
    return jsonify(filtered_courses)

@app.route('/api/labs', methods=['GET'])
def get_labs():
    resources = load_resources()
    labs = [r for r in resources if r.get('type') == 'lab']
    filtered_labs = apply_filters(labs, request.args)
    return jsonify(filtered_labs)

if __name__ == '__main__':
    # Run the Flask app on port 5000 in debug mode
    app.run(debug=True, host='0.0.0.0', port=5000)

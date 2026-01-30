"""
UIUC Campus Resource Finder
A web application helping UIUC students discover campus resources.
"""

from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__,
            template_folder='../templates',
            static_folder='../static')

def load_resources():
    """Load resources from JSON file."""
    json_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'resources.json')
    with open(json_path, 'r') as f:
        data = json.load(f)
    return data['resources']

RESOURCES = load_resources()


@app.route('/')
def index():
    """Home page."""
    categories = list(set([r['category'] for r in RESOURCES]))
    return render_template('index.html', categories=categories)


@app.route('/resources')
def resources():
    """Display all resources with optional filtering."""
    category = request.args.get('category', '')
    search = request.args.get('search', '').lower()

    filtered_resources = RESOURCES

    # Filter by category
    if category:
        filtered_resources = [r for r in filtered_resources if r['category'] == category]

    # Filter by search term
    if search:
        filtered_resources = [
            r for r in filtered_resources
            if search in r['name'].lower() or
               search in r['description'].lower() or
               any(search in tag for tag in r['tags'])
        ]

    categories = list(set([r['category'] for r in RESOURCES]))

    return render_template('resources.html',
                          resources=filtered_resources,
                          categories=categories,
                          selected_category=category,
                          search_term=search)


@app.route('/resource/<int:resource_id>')
def resource_detail(resource_id):
    """Display detailed information about a specific resource."""
    resource = next((r for r in RESOURCES if r['id'] == resource_id), None)

    if not resource:
        return "Resource not found", 404

    # Get related resources (same category)
    related = [r for r in RESOURCES
               if r['category'] == resource['category'] and r['id'] != resource_id][:3]

    return render_template('resource_detail.html',
                          resource=resource,
                          related_resources=related)


@app.route('/api/resources')
def api_resources():
    """API endpoint for resources."""
    return jsonify(RESOURCES)


@app.route('/api/search')
def api_search():
    """API endpoint for search."""
    query = request.args.get('q', '').lower()

    results = [
        r for r in RESOURCES
        if query in r['name'].lower() or
           query in r['description'].lower() or
           any(query in tag for tag in r['tags'])
    ]

    return jsonify(results)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

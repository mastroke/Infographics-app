"""Flask web application for AI playground."""
import os
import json
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from ai_playground import generate_infographic

app = Flask(__name__)
CORS(app)


@app.route('/')
def index():
    """Serve the main playground page."""
    return render_template('index.html')


@app.route('/api/generate', methods=['POST'])
def api_generate():
    """Generate infographic configuration from user input."""
    try:
        data = request.get_json()
        user_input = data.get('input', '')
        
        if not user_input:
            return jsonify({'error': 'Input is required'}), 400
        
        config = {
            'api_key': data.get('api_key') or os.environ.get('GOOGLE_CLOUD_API_KEY'),
            'model': data.get('model', 'gemini-pro'),
            'vertex_ai': data.get('vertex_ai', False),
        }
        
        result = generate_infographic(user_input, config)
        
        return jsonify({
            'success': True,
            'config': result
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


if __name__ == '__main__':
    app.run(debug=True, port=5000)


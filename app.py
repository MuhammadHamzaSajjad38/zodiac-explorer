from flask import Flask, render_template, request, jsonify
from zodiac_logic import get_zodiac_info

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/zodiac', methods=['POST'])
def get_zodiac():
    data = request.get_json()
    if not data or 'date' not in data:
        return jsonify({'error': 'No date provided'}), 400
    
    date_str = data['date'] # Expected format: YYYY-MM-DD
    try:
        parts = date_str.split('-')
        month = int(parts[1])
        day = int(parts[2])
    except (IndexError, ValueError):
        return jsonify({'error': 'Invalid date format. Use YYYY-MM-DD'}), 400
    
    info = get_zodiac_info(day, month)
    if not info:
        return jsonify({'error': 'Invalid date values'}), 400
        
    return jsonify(info)

if __name__ == '__main__':
    app.run(debug=True, port=5000)

import os, requests, base64
from flask import Flask, render_template, request, jsonify
from pathlib import Path

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
Path(UPLOAD_FOLDER).mkdir(exist_ok=True)

# ==========================================
# 🚀 STABLE v1 CONFIGURATION
# ==========================================
# Apni Bilkul Nayi API Key yahan sahi se quotes mein likhein
API_KEY = "AIzaSyDpfFD1M7MBQCbJ2jD27H5Pq5szeSDHs0Y"

# Forced v1 Stable Endpoint
MODEL_NAME = "gemini-2.0-flash-lite"
API_URL = f"https://generativelanguage.googleapis.com/v1/models/{MODEL_NAME}:generateContent?key={API_KEY}"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/generate', methods=['POST'])
def generate():
    file = request.files.get('image')
    if not file: 
        return jsonify({'success': False, 'error': 'No image selected'}), 400

    try:
        # Image process (Base64)
        image_data = base64.b64encode(file.read()).decode('utf-8')
        
        # Standard Payload
        payload = {
            "contents": [{
                "parts": [
                    {"text": "Give me 3 short, professional captions for this image."},
                    {
                        "inline_data": {
                            "mime_type": "image/jpeg", 
                            "data": image_data
                        }
                    }
                ]
            }]
        }

        # Request with timeout
        response = requests.post(API_URL, json=payload, timeout=30)
        result = response.json()

        if response.status_code == 200:
            # Success response
            caption_text = result['candidates'][0]['content']['parts'][0]['text']
            return jsonify({'success': True, 'captions': caption_text})
        
        else:
            # Detailed Error for debugging
            status = response.status_code
            msg = result.get('error', {}).get('message', 'Unknown Error')
            return jsonify({
                'success': False, 
                'error': f"Code {status}: {msg}"
            })

    except Exception as e:
        return jsonify({'success': False, 'error': f"System Error: {str(e)}"})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
"""
Flask Backend API for Encryption/Decryption Application
Handles text and image encryption/decryption via REST API
"""

from flask import Flask, request, jsonify, send_file, render_template
from flask_cors import CORS
import os
import base64
from werkzeug.utils import secure_filename
from crypto_utils import (
    encrypt_message_to_text,
    decrypt_message_from_text,
    CryptoManager
)

app = Flask(__name__)
CORS(app)

# Configure upload folder
UPLOAD_FOLDER = 'uploads'
ENCRYPTED_FOLDER = 'encrypted'
DECRYPTED_FOLDER = 'decrypted'

for folder in [UPLOAD_FOLDER, ENCRYPTED_FOLDER, DECRYPTED_FOLDER]:
    os.makedirs(folder, exist_ok=True)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['ENCRYPTED_FOLDER'] = ENCRYPTED_FOLDER
app.config['DECRYPTED_FOLDER'] = DECRYPTED_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size


@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')


@app.route('/api/encrypt/text', methods=['POST'])
def encrypt_text():
    """Encrypt text message"""
    try:
        data = request.get_json()
        message = data.get('message', '')
        password = data.get('password', '')
        
        if not message:
            return jsonify({'error': 'Message is required'}), 400
        
        if not password:
            return jsonify({'error': 'Password is required'}), 400
        
        encrypted_text = encrypt_message_to_text(message, password)
        
        return jsonify({
            'success': True,
            'encrypted': encrypted_text
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/decrypt/text', methods=['POST'])
def decrypt_text():
    """Decrypt text message"""
    try:
        data = request.get_json()
        encrypted_text = data.get('encrypted', '')
        password = data.get('password', '')
        
        if not encrypted_text:
            return jsonify({'error': 'Encrypted text is required'}), 400
        
        if not password:
            return jsonify({'error': 'Password is required'}), 400
        
        decrypted_message = decrypt_message_from_text(encrypted_text, password)
        
        return jsonify({
            'success': True,
            'decrypted': decrypted_message
        })
    
    except Exception as e:
        return jsonify({'error': f'Decryption failed: {str(e)}'}), 500


@app.route('/api/encrypt/image', methods=['POST'])
def encrypt_image():
    """Encrypt image file"""
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image file provided'}), 400
        
        file = request.files['image']
        password = request.form.get('password', '')
        
        if not password:
            return jsonify({'error': 'Password is required'}), 400
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Encrypt the image
        crypto = CryptoManager()
        key, salt = crypto.generate_key_from_password(password)
        crypto.set_key(key)
        
        encrypted_data = crypto.encrypt_image(filepath)
        
        # Save encrypted data
        encrypted_filename = f"{os.path.splitext(filename)[0]}_encrypted.enc"
        encrypted_filepath = os.path.join(app.config['ENCRYPTED_FOLDER'], encrypted_filename)
        
        crypto.save_encrypted_data(encrypted_data, encrypted_filepath, salt)
        
        # Clean up uploaded file
        os.remove(filepath)
        
        # Read encrypted file and convert to base64 for download
        with open(encrypted_filepath, 'rb') as f:
            encrypted_base64 = base64.b64encode(f.read()).decode()
        
        return jsonify({
            'success': True,
            'encrypted_file': encrypted_base64,
            'filename': encrypted_filename
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/decrypt/image', methods=['POST'])
def decrypt_image():
    """Decrypt image file"""
    try:
        if 'encrypted_file' not in request.files:
            return jsonify({'error': 'No encrypted file provided'}), 400
        
        file = request.files['encrypted_file']
        password = request.form.get('password', '')
        original_extension = request.form.get('extension', '.png')
        
        if not password:
            return jsonify({'error': 'Password is required'}), 400
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Save uploaded encrypted file
        filename = secure_filename(file.filename)
        encrypted_filepath = os.path.join(app.config['ENCRYPTED_FOLDER'], filename)
        file.save(encrypted_filepath)
        
        # Decrypt the image
        crypto = CryptoManager()
        encrypted_data, salt = crypto.load_encrypted_data(encrypted_filepath)
        key, _ = crypto.generate_key_from_password(password, salt)
        crypto.set_key(key)
        
        decrypted_data = crypto.decrypt_image(encrypted_data)
        
        # Save decrypted image
        decrypted_filename = f"{os.path.splitext(filename)[0]}_decrypted{original_extension}"
        decrypted_filepath = os.path.join(app.config['DECRYPTED_FOLDER'], decrypted_filename)
        
        with open(decrypted_filepath, 'wb') as f:
            f.write(decrypted_data)
        
        # Clean up encrypted file
        os.remove(encrypted_filepath)
        
        # Read decrypted image and convert to base64
        with open(decrypted_filepath, 'rb') as f:
            decrypted_base64 = base64.b64encode(f.read()).decode()
        
        return jsonify({
            'success': True,
            'decrypted_image': decrypted_base64,
            'filename': decrypted_filename
        })
    
    except Exception as e:
        return jsonify({'error': f'Decryption failed: {str(e)}'}), 500


@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'ok', 'message': 'Encryption API is running'})


if __name__ == '__main__':
    print("🔐 Starting Encryption/Decryption Server...")
    print("📍 Server running at: http://localhost:5000")
    print("💡 Open your browser and navigate to http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)

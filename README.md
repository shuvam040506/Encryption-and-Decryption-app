# 🔐 Message & Image Encryption/Decryption Web Application

A modern web application with a beautiful frontend and Flask backend that allows you to encrypt and decrypt both text messages and images using secure encryption algorithms.

## Features

✨ **Message Encryption**
- Encrypt any text message with a password
- Get encrypted output as base64 text format
- Decrypt encrypted messages back to original text
- Copy encrypted/decrypted output to clipboard
- Clean, modern web interface

🖼️ **Image Encryption**
- Encrypt any image file (PNG, JPG, BMP, GIF, TIFF)
- Download encrypted .enc files
- Decrypt encrypted files back to original images
- Preview images before encryption and after decryption
- Password-protected encryption

🌐 **Web Interface**
- Modern, responsive design
- Beautiful gradient UI
- Tab-based navigation
- Real-time feedback with toast notifications
- Mobile-friendly

🔒 **Security**
- Uses Fernet symmetric encryption (AES-128)
- PBKDF2 key derivation with SHA-256
- 100,000 iterations for password hashing
- Random salt generation for each encryption
- No virtual environment needed
- RESTful API backend

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Running the Application

1. Start the Flask server:
```bash
python app.py
```

2. Open your browser and navigate to:
```
http://localhost:5000
```

### Encrypting Messages

1. Go to the "📝 Message Encryption" tab
2. Enter your message in the input box
3. Enter a password
4. Click "🔒 Encrypt Message"
5. Copy the encrypted output from the result box

### Decrypting Messages

1. Go to the "📝 Message Encryption" tab
2. Paste the encrypted text in the input box
3. Enter the same password used for encryption
4. Click "🔓 Decrypt Message"
5. View the decrypted message in the output box

### Encrypting Images

1. Go to the "🖼️ Image Encryption" tab
2. Click the upload area to select an image
3. Preview your image
4. Enter a password
5. Click "🔒 Encrypt Image"
6. The encrypted .enc file will be automatically downloaded

### Decrypting Images

1. Go to the "🖼️ Image Encryption" tab
2. Scroll to the "Decrypt Images" section
3. Click to select your encrypted .enc file
4. Choose the original image format from the dropdown
5. Enter the password used for encryption
6. Click "🔓 Decrypt Image"
7. View the decrypted image and click "💾 Download Image" to save it

## File Structure

```
app/
├── app.py                    # Flask backend API
├── crypto_utils.py           # Encryption/decryption functions
├── requirements.txt          # Python dependencies
├── README.md                 # This file
├── templates/
│   └── index.html           # HTML frontend
├── static/
│   ├── styles.css           # CSS styling
│   └── script.js            # JavaScript logic
├── uploads/                 # Temporary image uploads (auto-created)
├── encrypted/               # Encrypted files storage (auto-created)
└── decrypted/               # Decrypted files storage (auto-created)
```

## API Endpoints

### POST `/api/encrypt/text`
Encrypt a text message
```json
Request: {"message": "Hello", "password": "secret"}
Response: {"success": true, "encrypted": "base64_encrypted_data"}
```

### POST `/api/decrypt/text`
Decrypt a text message
```json
Request: {"encrypted": "base64_data", "password": "secret"}
Response: {"success": true, "decrypted": "Hello"}
```

### POST `/api/encrypt/image`
Encrypt an image file
```
Form Data: image (file), password (string)
Response: {"success": true, "encrypted_file": "base64_data", "filename": "image_encrypted.enc"}
```

### POST `/api/decrypt/image`
Decrypt an image file
```
Form Data: encrypted_file (file), password (string), extension (string)
Response: {"success": true, "decrypted_image": "base64_data", "filename": "image_decrypted.png"}
```

## How It Works

### Text Encryption
- Text is encrypted using Fernet (symmetric encryption)
- Password is converted to encryption key using PBKDF2
- Encrypted data and salt are combined and encoded as base64
- Format: `salt.encrypted_data` (both in base64)

### Image Encryption
- Image file is read as binary data
- Binary data is encrypted using Fernet
- Salt (16 bytes) + encrypted data saved to .enc file
- Original image format is preserved after decryption

## Security Notes

⚠️ **Important Security Information:**
- Always use strong, unique passwords
- Keep your passwords secure and don't share them
- Encrypted files can only be decrypted with the correct password
- If you lose the password, the data cannot be recovered
- The application uses industry-standard encryption algorithms

## Requirements

- Python 3.7 or higher
- Flask 3.0.0
- Flask-CORS 4.0.0
- cryptography 41.0.5+
- Modern web browser (Chrome, Firefox, Edge, Safari)

## Supported Image Formats

- PNG
- JPEG/JPG
- BMP
- GIF
- TIFF

## License

This project is open source and available for personal and educational use.

## Author

Created with ❤️ for secure communication and data protection.

// Global variables
let encryptedImageData = null;
let decryptedImageData = null;
let decryptedImageFilename = null;

// Tab switching
document.querySelectorAll('.tab-btn').forEach(button => {
    button.addEventListener('click', () => {
        const tabName = button.getAttribute('data-tab');
        
        // Remove active class from all tabs and contents
        document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
        document.querySelectorAll('.tab-content').forEach(content => content.classList.remove('active'));
        
        // Add active class to clicked tab and corresponding content
        button.classList.add('active');
        document.getElementById(tabName).classList.add('active');
    });
});

// Toggle password visibility
function togglePassword(inputId) {
    const input = document.getElementById(inputId);
    const button = input.nextElementSibling;
    
    if (input.type === 'password') {
        input.type = 'text';
        button.textContent = '🙈';
    } else {
        input.type = 'password';
        button.textContent = '👁️';
    }
}

// Show toast notification
function showToast(message, type = 'success') {
    const toast = document.getElementById('toast');
    toast.textContent = message;
    toast.className = `toast ${type} show`;
    
    setTimeout(() => {
        toast.classList.remove('show');
    }, 3000);
}

// Encrypt text message
async function encryptMessage() {
    const message = document.getElementById('msg-input').value.trim();
    const password = document.getElementById('msg-password').value;
    
    if (!message) {
        showToast('Please enter a message to encrypt', 'warning');
        return;
    }
    
    if (!password) {
        showToast('Please enter a password', 'warning');
        return;
    }
    
    // Show loading
    document.getElementById('msg-loading').style.display = 'block';
    document.getElementById('msg-result').style.display = 'none';
    
    try {
        const response = await fetch('/api/encrypt/text', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ message, password })
        });
        
        const data = await response.json();
        
        if (data.success) {
            document.getElementById('msg-output').value = data.encrypted;
            document.getElementById('msg-result').style.display = 'block';
            showToast('Message encrypted successfully!', 'success');
        } else {
            showToast(data.error || 'Encryption failed', 'error');
        }
    } catch (error) {
        showToast('Error: ' + error.message, 'error');
    } finally {
        document.getElementById('msg-loading').style.display = 'none';
    }
}

// Decrypt text message
async function decryptMessage() {
    const encrypted = document.getElementById('msg-input').value.trim();
    const password = document.getElementById('msg-password').value;
    
    if (!encrypted) {
        showToast('Please enter encrypted text to decrypt', 'warning');
        return;
    }
    
    if (!password) {
        showToast('Please enter a password', 'warning');
        return;
    }
    
    // Show loading
    document.getElementById('msg-loading').style.display = 'block';
    document.getElementById('msg-result').style.display = 'none';
    
    try {
        const response = await fetch('/api/decrypt/text', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ encrypted, password })
        });
        
        const data = await response.json();
        
        if (data.success) {
            document.getElementById('msg-output').value = data.decrypted;
            document.getElementById('msg-result').style.display = 'block';
            showToast('Message decrypted successfully!', 'success');
        } else {
            showToast(data.error || 'Decryption failed', 'error');
        }
    } catch (error) {
        showToast('Error: ' + error.message, 'error');
    } finally {
        document.getElementById('msg-loading').style.display = 'none';
    }
}

// Copy output to clipboard
function copyOutput() {
    const output = document.getElementById('msg-output');
    output.select();
    document.execCommand('copy');
    showToast('Copied to clipboard!', 'success');
}

// Preview image before encryption
function previewImage(type) {
    const input = document.getElementById(`${type}-image-input`);
    const preview = document.getElementById(`${type}-preview`);
    const previewImg = document.getElementById(`${type}-preview-img`);
    const filenameSpan = document.getElementById(`${type}-filename`);
    
    if (input.files && input.files[0]) {
        const reader = new FileReader();
        
        reader.onload = function(e) {
            previewImg.src = e.target.result;
            preview.style.display = 'block';
            filenameSpan.textContent = input.files[0].name;
        };
        
        reader.readAsDataURL(input.files[0]);
    }
}

// Handle encrypted file selection
function handleEncryptedFile() {
    const input = document.getElementById('decrypt-image-input');
    const filenameSpan = document.getElementById('decrypt-filename');
    
    if (input.files && input.files[0]) {
        filenameSpan.textContent = input.files[0].name;
    }
}

// Encrypt image
async function encryptImage() {
    const input = document.getElementById('encrypt-image-input');
    const password = document.getElementById('encrypt-password').value;
    
    if (!input.files || !input.files[0]) {
        showToast('Please select an image to encrypt', 'warning');
        return;
    }
    
    if (!password) {
        showToast('Please enter a password', 'warning');
        return;
    }
    
    // Show loading
    document.getElementById('encrypt-loading').style.display = 'block';
    
    try {
        const formData = new FormData();
        formData.append('image', input.files[0]);
        formData.append('password', password);
        
        const response = await fetch('/api/encrypt/image', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (data.success) {
            // Download encrypted file
            const blob = base64ToBlob(data.encrypted_file);
            downloadFile(blob, data.filename);
            
            showToast('Image encrypted successfully! File downloaded.', 'success');
            
            // Clear form
            input.value = '';
            document.getElementById('encrypt-password').value = '';
            document.getElementById('encrypt-preview').style.display = 'none';
            document.getElementById('encrypt-filename').textContent = 'Choose an image to encrypt';
        } else {
            showToast(data.error || 'Encryption failed', 'error');
        }
    } catch (error) {
        showToast('Error: ' + error.message, 'error');
    } finally {
        document.getElementById('encrypt-loading').style.display = 'none';
    }
}

// Decrypt image
async function decryptImage() {
    const input = document.getElementById('decrypt-image-input');
    const password = document.getElementById('decrypt-password').value;
    const extension = document.getElementById('image-extension').value;
    
    if (!input.files || !input.files[0]) {
        showToast('Please select an encrypted file', 'warning');
        return;
    }
    
    if (!password) {
        showToast('Please enter a password', 'warning');
        return;
    }
    
    // Show loading
    document.getElementById('decrypt-loading').style.display = 'block';
    document.getElementById('decrypt-preview').style.display = 'none';
    
    try {
        const formData = new FormData();
        formData.append('encrypted_file', input.files[0]);
        formData.append('password', password);
        formData.append('extension', extension);
        
        const response = await fetch('/api/decrypt/image', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (data.success) {
            // Display decrypted image
            const imageUrl = 'data:image/png;base64,' + data.decrypted_image;
            document.getElementById('decrypt-preview-img').src = imageUrl;
            document.getElementById('decrypt-preview').style.display = 'block';
            
            // Store for download
            decryptedImageData = data.decrypted_image;
            decryptedImageFilename = data.filename;
            
            showToast('Image decrypted successfully!', 'success');
            
            // Clear password
            document.getElementById('decrypt-password').value = '';
        } else {
            showToast(data.error || 'Decryption failed', 'error');
        }
    } catch (error) {
        showToast('Error: ' + error.message, 'error');
    } finally {
        document.getElementById('decrypt-loading').style.display = 'none';
    }
}

// Download decrypted image
function downloadDecryptedImage() {
    if (!decryptedImageData) {
        showToast('No decrypted image to download', 'warning');
        return;
    }
    
    const blob = base64ToBlob(decryptedImageData);
    downloadFile(blob, decryptedImageFilename);
    showToast('Image downloaded!', 'success');
}

// Helper: Convert base64 to Blob
function base64ToBlob(base64) {
    const byteString = atob(base64);
    const ab = new ArrayBuffer(byteString.length);
    const ia = new Uint8Array(ab);
    
    for (let i = 0; i < byteString.length; i++) {
        ia[i] = byteString.charCodeAt(i);
    }
    
    return new Blob([ab]);
}

// Helper: Download file
function downloadFile(blob, filename) {
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
}

// Handle Enter key for message encryption
document.getElementById('msg-password').addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
        encryptMessage();
    }
});

// Handle Enter key for password fields
document.getElementById('encrypt-password').addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
        encryptImage();
    }
});

document.getElementById('decrypt-password').addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
        decryptImage();
    }
});

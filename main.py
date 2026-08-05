"""
Encryption & Decryption Application
A GUI application for encrypting and decrypting messages and images
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
import os
from crypto_utils import (
    encrypt_message_to_text,
    decrypt_message_from_text,
    encrypt_image_to_file,
    decrypt_image_from_file
)


class CryptoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Message & Image Encryption/Decryption Tool")
        self.root.geometry("700x600")
        self.root.resizable(False, False)
        
        # Apply a modern style
        style = ttk.Style()
        style.theme_use('clam')
        
        # Create notebook (tabs)
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Create tabs
        self.message_tab = ttk.Frame(self.notebook)
        self.image_tab = ttk.Frame(self.notebook)
        
        self.notebook.add(self.message_tab, text="📝 Message Encryption")
        self.notebook.add(self.image_tab, text="🖼️ Image Encryption")
        
        self.setup_message_tab()
        self.setup_image_tab()
    
    def setup_message_tab(self):
        """Setup the message encryption/decryption tab"""
        frame = ttk.Frame(self.message_tab, padding="10")
        frame.pack(fill='both', expand=True)
        
        # Title
        title = ttk.Label(frame, text="Encrypt or Decrypt Text Messages", 
                         font=('Arial', 14, 'bold'))
        title.pack(pady=(0, 15))
        
        # Input section
        input_frame = ttk.LabelFrame(frame, text="Input Message", padding="10")
        input_frame.pack(fill='both', expand=True, pady=(0, 10))
        
        self.msg_input = scrolledtext.ScrolledText(input_frame, height=8, 
                                                    font=('Consolas', 10))
        self.msg_input.pack(fill='both', expand=True)
        
        # Password section
        pwd_frame = ttk.Frame(frame)
        pwd_frame.pack(fill='x', pady=(0, 10))
        
        ttk.Label(pwd_frame, text="Password:", font=('Arial', 10)).pack(side='left')
        self.msg_password = ttk.Entry(pwd_frame, show="*", font=('Arial', 10))
        self.msg_password.pack(side='left', fill='x', expand=True, padx=(10, 0))
        
        # Buttons
        btn_frame = ttk.Frame(frame)
        btn_frame.pack(fill='x', pady=(0, 10))
        
        ttk.Button(btn_frame, text="🔒 Encrypt Message", 
                  command=self.encrypt_message).pack(side='left', expand=True, 
                                                      padx=(0, 5))
        ttk.Button(btn_frame, text="🔓 Decrypt Message", 
                  command=self.decrypt_message).pack(side='left', expand=True, 
                                                      padx=(5, 0))
        
        # Output section
        output_frame = ttk.LabelFrame(frame, text="Output", padding="10")
        output_frame.pack(fill='both', expand=True)
        
        self.msg_output = scrolledtext.ScrolledText(output_frame, height=8, 
                                                     font=('Consolas', 10))
        self.msg_output.pack(fill='both', expand=True)
        
        # Copy button
        ttk.Button(frame, text="📋 Copy Output", 
                  command=self.copy_message_output).pack(pady=(10, 0))
    
    def setup_image_tab(self):
        """Setup the image encryption/decryption tab"""
        frame = ttk.Frame(self.image_tab, padding="10")
        frame.pack(fill='both', expand=True)
        
        # Title
        title = ttk.Label(frame, text="Encrypt or Decrypt Images", 
                         font=('Arial', 14, 'bold'))
        title.pack(pady=(0, 20))
        
        # Encryption section
        encrypt_frame = ttk.LabelFrame(frame, text="Encrypt Image", padding="15")
        encrypt_frame.pack(fill='x', pady=(0, 15))
        
        self.enc_image_path = tk.StringVar()
        ttk.Label(encrypt_frame, text="Select Image to Encrypt:").pack(anchor='w')
        
        path_frame1 = ttk.Frame(encrypt_frame)
        path_frame1.pack(fill='x', pady=(5, 10))
        ttk.Entry(path_frame1, textvariable=self.enc_image_path, 
                 state='readonly').pack(side='left', fill='x', expand=True)
        ttk.Button(path_frame1, text="Browse", 
                  command=self.browse_encrypt_image).pack(side='left', padx=(5, 0))
        
        pwd_frame1 = ttk.Frame(encrypt_frame)
        pwd_frame1.pack(fill='x', pady=(0, 10))
        ttk.Label(pwd_frame1, text="Password:").pack(side='left')
        self.enc_password = ttk.Entry(pwd_frame1, show="*")
        self.enc_password.pack(side='left', fill='x', expand=True, padx=(10, 0))
        
        ttk.Button(encrypt_frame, text="🔒 Encrypt Image", 
                  command=self.encrypt_image).pack()
        
        # Decryption section
        decrypt_frame = ttk.LabelFrame(frame, text="Decrypt Image", padding="15")
        decrypt_frame.pack(fill='x')
        
        self.dec_image_path = tk.StringVar()
        ttk.Label(decrypt_frame, text="Select Encrypted File:").pack(anchor='w')
        
        path_frame2 = ttk.Frame(decrypt_frame)
        path_frame2.pack(fill='x', pady=(5, 10))
        ttk.Entry(path_frame2, textvariable=self.dec_image_path, 
                 state='readonly').pack(side='left', fill='x', expand=True)
        ttk.Button(path_frame2, text="Browse", 
                  command=self.browse_decrypt_image).pack(side='left', padx=(5, 0))
        
        pwd_frame2 = ttk.Frame(decrypt_frame)
        pwd_frame2.pack(fill='x', pady=(0, 10))
        ttk.Label(pwd_frame2, text="Password:").pack(side='left')
        self.dec_password = ttk.Entry(pwd_frame2, show="*")
        self.dec_password.pack(side='left', fill='x', expand=True, padx=(10, 0))
        
        ttk.Button(decrypt_frame, text="🔓 Decrypt Image", 
                  command=self.decrypt_image).pack()
    
    def encrypt_message(self):
        """Encrypt text message"""
        message = self.msg_input.get("1.0", tk.END).strip()
        password = self.msg_password.get()
        
        if not message:
            messagebox.showwarning("Warning", "Please enter a message to encrypt!")
            return
        
        if not password:
            messagebox.showwarning("Warning", "Please enter a password!")
            return
        
        try:
            encrypted = encrypt_message_to_text(message, password)
            self.msg_output.delete("1.0", tk.END)
            self.msg_output.insert("1.0", encrypted)
            messagebox.showinfo("Success", "Message encrypted successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Encryption failed: {str(e)}")
    
    def decrypt_message(self):
        """Decrypt text message"""
        encrypted_text = self.msg_input.get("1.0", tk.END).strip()
        password = self.msg_password.get()
        
        if not encrypted_text:
            messagebox.showwarning("Warning", "Please enter encrypted text to decrypt!")
            return
        
        if not password:
            messagebox.showwarning("Warning", "Please enter a password!")
            return
        
        try:
            decrypted = decrypt_message_from_text(encrypted_text, password)
            self.msg_output.delete("1.0", tk.END)
            self.msg_output.insert("1.0", decrypted)
            messagebox.showinfo("Success", "Message decrypted successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Decryption failed: {str(e)}")
    
    def copy_message_output(self):
        """Copy output to clipboard"""
        output = self.msg_output.get("1.0", tk.END).strip()
        if output:
            self.root.clipboard_clear()
            self.root.clipboard_append(output)
            messagebox.showinfo("Success", "Output copied to clipboard!")
        else:
            messagebox.showwarning("Warning", "No output to copy!")
    
    def browse_encrypt_image(self):
        """Browse for image to encrypt"""
        filename = filedialog.askopenfilename(
            title="Select Image to Encrypt",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.bmp *.gif *.tiff"),
                ("All files", "*.*")
            ]
        )
        if filename:
            self.enc_image_path.set(filename)
    
    def browse_decrypt_image(self):
        """Browse for encrypted file to decrypt"""
        filename = filedialog.askopenfilename(
            title="Select Encrypted File",
            filetypes=[
                ("Encrypted files", "*.enc"),
                ("All files", "*.*")
            ]
        )
        if filename:
            self.dec_image_path.set(filename)
    
    def encrypt_image(self):
        """Encrypt selected image"""
        image_path = self.enc_image_path.get()
        password = self.enc_password.get()
        
        if not image_path:
            messagebox.showwarning("Warning", "Please select an image to encrypt!")
            return
        
        if not password:
            messagebox.showwarning("Warning", "Please enter a password!")
            return
        
        if not os.path.exists(image_path):
            messagebox.showerror("Error", "Selected file does not exist!")
            return
        
        # Ask for output location
        output_path = filedialog.asksaveasfilename(
            title="Save Encrypted File As",
            defaultextension=".enc",
            filetypes=[("Encrypted files", "*.enc"), ("All files", "*.*")]
        )
        
        if not output_path:
            return
        
        try:
            encrypt_image_to_file(image_path, output_path, password)
            messagebox.showinfo("Success", 
                              f"Image encrypted successfully!\nSaved to: {output_path}")
            self.enc_image_path.set("")
            self.enc_password.delete(0, tk.END)
        except Exception as e:
            messagebox.showerror("Error", f"Encryption failed: {str(e)}")
    
    def decrypt_image(self):
        """Decrypt selected encrypted file"""
        encrypted_path = self.dec_image_path.get()
        password = self.dec_password.get()
        
        if not encrypted_path:
            messagebox.showwarning("Warning", "Please select an encrypted file!")
            return
        
        if not password:
            messagebox.showwarning("Warning", "Please enter a password!")
            return
        
        if not os.path.exists(encrypted_path):
            messagebox.showerror("Error", "Selected file does not exist!")
            return
        
        # Ask for output location
        output_path = filedialog.asksaveasfilename(
            title="Save Decrypted Image As",
            defaultextension=".png",
            filetypes=[
                ("PNG files", "*.png"),
                ("JPEG files", "*.jpg"),
                ("All files", "*.*")
            ]
        )
        
        if not output_path:
            return
        
        try:
            decrypt_image_from_file(encrypted_path, output_path, password)
            messagebox.showinfo("Success", 
                              f"Image decrypted successfully!\nSaved to: {output_path}")
            self.dec_image_path.set("")
            self.dec_password.delete(0, tk.END)
        except Exception as e:
            messagebox.showerror("Error", f"Decryption failed: {str(e)}")


def main():
    root = tk.Tk()
    app = CryptoApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()

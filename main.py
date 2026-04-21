from os import urandom
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.backends import default_backend

def generate_key():
    return urandom(32)

def encrypt(plaintext, key):
    iv = urandom(12)
    cipher = Cipher(algorithms.AES(key), modes.GCM(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    padder = padding.PKCS7(128).padder()
    padded_data = padder.update(plaintext) + padder.finalize()
    ciphertext = encryptor.update(padded_data) + encryptor.finalize()
    return iv + ciphertext + encryptor.tag

def decrypt(ciphertext, key):
    iv = ciphertext[:12]
    ciphertext = ciphertext[12:-16]
    tag = ciphertext[-16:]
    cipher = Cipher(algorithms.AES(key), modes.GCM(iv, tag), backend=default_backend())
    decryptor = cipher.decryptor()
    padded_data = decryptor.update(ciphertext) + decryptor.finalize()
    unpadder = padding.PKCS7(128).unpadder()
    return unpadder.update(padded_data) + unpadder.finalize()

key = generate_key()
plaintext = b'Hello, World!'
ciphertext = encrypt(plaintext, key)
print(ciphertext)
decrypted_text = decrypt(ciphertext, key)
print(decrypted_text)

def main():
    key = generate_key()
    plaintext = b'Hello, World!'
    ciphertext = encrypt(plaintext, key)
    decrypted_text = decrypt(ciphertext, key)
    print(f'Ciphertext: {ciphertext}')
    print(f'Decrypted Text: {decrypted_text}')

if __name__ == '__main__':
    main()
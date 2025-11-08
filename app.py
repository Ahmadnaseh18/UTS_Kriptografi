from flask import Flask, render_template, request
import base64
app = Flask(__name__)

# === Fungsi Caesar Cipher ===
def caesar_cipher(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            shift_base = 65 if char.isupper() else 97
            result += chr((ord(char) - shift_base + shift) % 26 + shift_base)
        else:
            result += char
    return result

# === Fungsi Vigenere Cipher ===
def vigenere_cipher(text, key, mode="encrypt"):
    key = key.upper()
    result = ""
    key_index = 0
    for char in text:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - 65
            if mode == "decrypt":
                shift = -shift
            base = 65 if char.isupper() else 97
            result += chr((ord(char) - base + shift) % 26 + base)
            key_index += 1
        else:
            result += char
    return result

# === Fungsi XOR Cipher ===
def xor_cipher_encode(text, key):
    result_bytes = bytes([ord(text[i]) ^ ord(key[i % len(key)]) for i in range(len(text))])
    return base64.b64encode(result_bytes).decode('utf-8')
def xor_cipher_decode(encoded_text, key):
    cipher_bytes = base64.b64decode(encoded_text)
    result = ''.join([chr(cipher_bytes[i] ^ ord(key[i % len(key)])) for i in range(len(cipher_bytes))])
    return result

# === Kombinasi Caesar + Vigenere + XOR ===
def encrypt(text, caesar_key, vigenere_key, xor_key):
    step1 = caesar_cipher(text, caesar_key)
    step2 = vigenere_cipher(step1, vigenere_key, "encrypt")
    step3 = xor_cipher_encode(step2, xor_key)  # output base64 string
    return step3
def decrypt(text, caesar_key, vigenere_key, xor_key):
    step1 = xor_cipher_decode(text, xor_key)  # decode base64 lalu xor decrypt
    step2 = vigenere_cipher(step1, vigenere_key, "decrypt")
    step3 = caesar_cipher(step2, -caesar_key)
    return step3

# === ROUTE WEB ===
@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    mode = ""
    if request.method == "POST":
        text = request.form.get("text", "")
        caesar_key = request.form.get("caesar_key", "0")
        vigenere_key = request.form.get("vigenere_key", "")
        xor_key = request.form.get("xor_key", "")
        mode = request.form.get("mode", "")

        try:
            caesar_key = int(caesar_key)
        except ValueError:
            caesar_key = 0
        if not all([text, vigenere_key, xor_key, mode]):
            result = "Error: Semua field harus diisi."
        else:
            if mode == "encrypt":
                result = encrypt(text, caesar_key, vigenere_key, xor_key)
            elif mode == "decrypt":
                result = decrypt(text, caesar_key, vigenere_key, xor_key)
            else:
                result = "Mode tidak valid."

    return render_template("index.html", result=result, mode=mode)

if __name__ == "__main__":
    app.run(debug=True)

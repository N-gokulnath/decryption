import base64

def xor_encrypt_decrypt(data, key):
    return ''.join(chr(ord(c) ^ ord(k)) for c, k in zip(data, key * (len(data) // len(key) + 1)))

# Step 1: Read the encrypted Base64 content
with open('sahil.py.enc', 'r') as file:
    encrypted_script_base64 = file.read()

# Step 2: Decrypt
key = '@SahilModzOwner'
encrypted_script = base64.b64decode(encrypted_script_base64).decode()
decrypted_script = xor_encrypt_decrypt(encrypted_script, key)

# Step 3: Bypass the protection (e.g., comment out verify())
# You can extend this if needed
decrypted_script = decrypted_script.replace("verify()", "#verify()")

# Step 4: Save to a new .py file for manual inspection
with open('decrypted_sahil.py', 'w', encoding='utf-8') as out_file:
    out_file.write(decrypted_script)

print("✅ Decryption complete. Check 'decrypted_sahil.py'")

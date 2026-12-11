
# XOR Decryption Tool

# Get the XOR key from the user
key_input = input("Enter XOR key: ").strip()

# Convert the key into an integer
key = int(key_input, 0)

# Make sure the key is a single byte
if not 0 <= key <= 255:
    raise ValueError("Key must be between 0 and 255")

# Get the encrypted message in hexadecimal
ciphertext_hex = input("Enter ciphertext (HEX): ").strip()

# Convert hexadecimal into bytes
ciphertext = bytes.fromhex(ciphertext_hex)

# Decrypt each byte using XOR
plaintext = bytes(byte ^ key for byte in ciphertext)

# Display the original message
print("Decrypted message:", plaintext.decode("utf-8", errors="replace"))


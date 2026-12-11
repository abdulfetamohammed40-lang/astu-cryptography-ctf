# ASTU Cryptography CTF

## About the Project

This repository contains my solutions to four beginner-level cryptography challenges from the ASTU Cybersecurity Bootcamp.

The project helped me understand basic encoding, decoding, hashing, and XOR encryption.

## Challenges and Solutions

### Mission 01: Binary Code
- **Technique:** Binary to ASCII conversion
- **Flag:** `astuEC{bits_make_bytes}`

### Mission 02: Hash Detective
- **Technique:** SHA-256 hash identification and lookup
- **Recovered text:** `hello`
- **Flag:** `astuEC{hello}`

### Mission 03: Multi-Layer Encoding
- **Techniques:** Hexadecimal and Base64 decoding
- **Flag:** `astuEC{decode_the_layers}`

### Mission 04: XOR – The Missing Key
- **Technique:** XOR decryption
- **Key:** `0x2a` (42 in decimal)
- **Flag:** `astuEC{xor_needs_a_key}`

## Python XOR Decryption Tool

I created a Python program called `xor_decrypt.py` to decrypt hexadecimal ciphertext using an XOR key.

The program:
1. Takes an XOR key from the user.
2. Accepts ciphertext in hexadecimal format.
3. Converts the hexadecimal input into bytes.
4. Applies XOR to decrypt the message.
5. Displays the decrypted text.

## What I Learned

- How binary represents text.
- The difference between encoding and encryption.
- How hash values can be identified and looked up.
- How to decode multiple layers of encoded data.
- How XOR encryption and decryption work.
- How to write and run a simple Python program.
- How to create and manage a GitHub repository.

## Repository Contents

- `xor_decrypt.py` – Python XOR decryption program.
- `README.md` – Project description and summary.
- `screenshots/` – Evidence of challenge solutions (to be added).
- `writeup.pdf` – Detailed assignment write-up (to be added).

## Conclusion

This project gave me practical experience with basic cryptography concepts and Python programming. It also helped me develop confidence in using cybersecurity tools and GitHub.

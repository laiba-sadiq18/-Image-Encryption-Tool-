# Image Encryption & Decryption Tool

A Python-based image security tool that encrypts and decrypts images using **XOR Encryption** with a seed-based key generation system.

## Features

- Encrypts any image file using XOR bitwise operations
- Lossless decryption — restores the original image perfectly
- Seed-based key management for secure and reproducible encryption
- Side-by-side visual comparison of original, encrypted, and decrypted images

## Tech Stack

- **Language:** Python 3
- **Libraries:** OpenCV, NumPy
- **Encryption:** XOR Cipher with seed-based key matrix

## Installation

Install the required libraries:

```bash
pip install opencv-python numpy
```

## How to Run

1. Place your image file (e.g. `sample.jpg`) in the same folder as the script.
2. Set your secret seed in the script:
   ```python
   ENCRYPTION_SEED = 12345
   ```
3. Run the script:
   ```bash
   python image_encryption.py
   ```

The tool will automatically:
- Encrypt the image → save as `encrypted.png`
- Decrypt the image → save as `decrypted.png`
- Display all three images side by side

> If no image is provided, a random test image is generated automatically.

## How It Works

XOR encryption works on the property:

```
Encrypted = Original XOR Key
Decrypted = Encrypted XOR Key = Original
```

A random key matrix is generated using a fixed seed (NumPy), ensuring the same key is always reproduced for decryption without storing it separately.

## Sample Output

```
[INFO] Creating test image...
[OK] Image encrypted successfully -> encrypted.png
[OK] Image decrypted successfully -> decrypted.png

All steps complete.
  Original  : sample.jpg
  Encrypted : encrypted.png
  Decrypted : decrypted.png
```

## Security Note

This is an academic demonstration of XOR encryption concepts. For production use, industry-standard encryption libraries (e.g. AES via PyCryptodome) are recommended.

## Author

**Shahzadi Laiba** — Final-Year Software Engineering Student  
Wah Engineering College, University of Wah

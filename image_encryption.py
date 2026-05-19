# ============================================================
#  Image Encryption & Decryption Tool — XOR Encryption
#  Author : Shahzadi Laiba
#  Tech   : Python, OpenCV, NumPy
# ============================================================

import cv2
import numpy as np
import os


def generate_key(shape, seed=42):
    """
    Generate a reproducible random key matrix matching the image shape.
    The same seed always produces the same key — needed for decryption.
    """
    np.random.seed(seed)
    return np.random.randint(0, 256, shape, dtype=np.uint8)


def encrypt_image(input_path, output_path, seed=42):
    """
    Encrypt an image using XOR encryption.

    Args:
        input_path  : Path to the original image file.
        output_path : Path to save the encrypted image.
        seed        : Integer seed used to generate the encryption key.
    """
    # Load the image
    image = cv2.imread(input_path)
    if image is None:
        print(f"[ERROR] Could not load image: {input_path}")
        return False

    # Generate key matching the image dimensions
    key = generate_key(image.shape, seed)

    # XOR each pixel with the key
    encrypted = cv2.bitwise_xor(image, key)

    # Save the encrypted image
    cv2.imwrite(output_path, encrypted)
    print(f"[OK] Image encrypted successfully -> {output_path}")
    return True


def decrypt_image(encrypted_path, output_path, seed=42):
    """
    Decrypt an XOR-encrypted image.
    XOR is its own inverse: (image XOR key) XOR key = image

    Args:
        encrypted_path : Path to the encrypted image file.
        output_path    : Path to save the decrypted (restored) image.
        seed           : Must be the same seed used during encryption.
    """
    # Load the encrypted image
    encrypted = cv2.imread(encrypted_path)
    if encrypted is None:
        print(f"[ERROR] Could not load encrypted image: {encrypted_path}")
        return False

    # Regenerate the same key using the same seed
    key = generate_key(encrypted.shape, seed)

    # XOR again to recover the original
    decrypted = cv2.bitwise_xor(encrypted, key)

    # Save the decrypted image
    cv2.imwrite(output_path, decrypted)
    print(f"[OK] Image decrypted successfully -> {output_path}")
    return True


def show_images(original_path, encrypted_path, decrypted_path):
    """Display original, encrypted, and decrypted images side by side."""
    original  = cv2.imread(original_path)
    encrypted = cv2.imread(encrypted_path)
    decrypted = cv2.imread(decrypted_path)

    if original is None or encrypted is None or decrypted is None:
        print("[WARN] Could not load one or more images for display.")
        return

    # Resize all to the same height for side-by-side display
    h = 300
    def resize(img):
        ratio = h / img.shape[0]
        return cv2.resize(img, (int(img.shape[1] * ratio), h))

    combined = np.hstack([resize(original), resize(encrypted), resize(decrypted)])

    cv2.imshow("Original | Encrypted | Decrypted", combined)
    print("\nPress any key to close the image window...")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


# ── Main ──────────────────────────────────────────────────

if __name__ == "__main__":
    # ── Configuration ──
    INPUT_IMAGE     = "sample.jpg"     # Place your image here
    ENCRYPTED_IMAGE = "encrypted.png"
    DECRYPTED_IMAGE = "decrypted.png"
    ENCRYPTION_SEED = 12345            # Change this to your secret key

    # Check if a sample image exists; create a test image if not
    if not os.path.exists(INPUT_IMAGE):
        print(f"[INFO] '{INPUT_IMAGE}' not found. Creating a test image...")
        test_img = np.random.randint(0, 256, (200, 200, 3), dtype=np.uint8)
        cv2.imwrite(INPUT_IMAGE, test_img)
        print(f"[INFO] Test image created: {INPUT_IMAGE}")

    print("\n--- IMAGE ENCRYPTION & DECRYPTION TOOL ---\n")

    # Encrypt
    success = encrypt_image(INPUT_IMAGE, ENCRYPTED_IMAGE, seed=ENCRYPTION_SEED)
    if not success:
        exit(1)

    # Decrypt
    success = decrypt_image(ENCRYPTED_IMAGE, DECRYPTED_IMAGE, seed=ENCRYPTION_SEED)
    if not success:
        exit(1)

    print("\nAll steps complete.")
    print(f"  Original  : {INPUT_IMAGE}")
    print(f"  Encrypted : {ENCRYPTED_IMAGE}")
    print(f"  Decrypted : {DECRYPTED_IMAGE}")

    # Show results
    show_images(INPUT_IMAGE, ENCRYPTED_IMAGE, DECRYPTED_IMAGE)

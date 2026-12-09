"""Basic 49 - Caesar Cipher

Shift letters through the alphabet to encrypt and decrypt.

Run:
    python caesar_cipher.py
"""
TEXT = "Attack at dawn!"
SHIFT = 3


def caesar(text, shift):
    result = []
    for char in text:
        if char.isalpha():
            base = ord("A") if char.isupper() else ord("a")
            result.append(chr((ord(char) - base + shift) % 26 + base))
        else:
            result.append(char)
    return "".join(result)


def main(text=None):
    text = text or TEXT
    encrypted = caesar(text, SHIFT)
    decrypted = caesar(encrypted, -SHIFT)
    print("Plain     :", text)
    print("Encrypted :", encrypted)
    print("Decrypted :", decrypted)
    print("Round trip:", decrypted == text)
    return encrypted


if __name__ == "__main__":
    main()

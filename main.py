from caesar_encryptor import CaesarEncryptor

def main():
    encryptor = CaesarEncryptor()
    encrypted = encryptor.encrypt("Hello!", 25)
    decrypted = encryptor.decrypt(encrypted, 25)
    print("Encrypted: ", encrypted)
    print("Decrypted: ", decrypted)


if __name__ == "__main__":
    main()

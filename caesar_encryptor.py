from alphabet import *


class CaesarEncryptor:
    def __init__(self, alphabet: Alphabet = Alphabet.english()):
        self._alphabet = alphabet

    def encrypt(self, plain: str, key: int = 3) -> str:
        if key < 1 or key > len(self._alphabet.letters):
            raise ValueError("key must be between 1 and the length of the plain")
        result = ""
        for letter in plain:
            if letter.upper() in self._alphabet.letters:
                is_lower = letter.islower()
                letter_index = self._alphabet.letters.index(letter.upper())
                new_letter = self._alphabet.letters[(letter_index + key) % len(self._alphabet.letters)]
                if is_lower:
                    new_letter = new_letter.lower()
                result += new_letter
            else:
                result += letter
        return result

    def decrypt(self, cipher: str, key: int = 3) -> str:
        if key < 1 or key > len(self._alphabet.letters):
            raise ValueError("key must be between 1 and the length of the cipher")
        result = ""
        for letter in cipher:
            if letter.upper() in self._alphabet.letters:
                is_lower = letter.islower()
                letter_index = self._alphabet.letters.index(letter.upper())
                new_letter = self._alphabet.letters[
                    (letter_index - key + len(self._alphabet.letters)) % len(self._alphabet.letters)]
                if is_lower:
                    new_letter = new_letter.lower()
                result += new_letter
            else:
                result += letter
        return result

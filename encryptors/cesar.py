from alphabet import Alphabet
from encryptor import Encryptor


class Cesar(Encryptor[str]):
    def __init__(self, alphabet: Alphabet):
        self._alphabet = alphabet

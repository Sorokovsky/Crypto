from typing import TypeVar, Generic

EncryptorType = TypeVar("EncryptorType")


class Encryptor(Generic[EncryptorType]):
    def encrypt(self, plain: EncryptorType):
        pass

    def decrypt(self, cypher: EncryptorType):
        pass

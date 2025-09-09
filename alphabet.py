class Alphabet:
    name: str
    letters: [str]

    def __init__(self, name: str, letters: str):
        self.name = name
        self.letters = list(letters)

    @property
    def name(self) -> str:
        return self.name

    @property
    def letters(self) -> [str]:
        return self.letters

    @staticmethod
    def ukrainian():
        return Alphabet("Ukrainian", "АБВГДЕЄЖЗИІЇЙКЛМНОПРСТУФХЦЧШЩЮЯ")

    @staticmethod
    def english():
        return Alphabet("English", "ABCDEFGHIJKLMNOPQRSTUVWXYZ")

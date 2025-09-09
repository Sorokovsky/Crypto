class Alphabet:
    name: str
    letters: [str]

    def __init__(self, name: str, letters: str):
        self._name = name
        self._letters = list(letters)

    @property
    def name(self) -> str:
        return self._name

    @property
    def letters(self) -> list[str]:
        return self._letters

    @staticmethod
    def ukrainian() -> 'Alphabet':
        return Alphabet("Ukrainian", "АБВГДЕЄЖЗИІЇЙКЛМНОПРСТУФХЦЧШЩЮЯ")

    @staticmethod
    def english() -> 'Alphabet':
        return Alphabet("English", "ABCDEFGHIJKLMNOPQRSTUVWXYZ")

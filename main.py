from alphabet import Alphabet


def main():
    alphabet = Alphabet.ukrainian()
    print(alphabet.get_letters())
    print(alphabet.get_name())


if __name__ == "__main__":
    main()

TEXTS = [
    '''Situated about 10 miles west of Kemmerer,
    Fossil Butte is a ruggedly impressive
    topographic feature that rises sharply
    some 1000 feet above Twin Creek Valley
    to an elevation of more than 7500 feet
    above sea level. The butte is located just
    north of US 30 and the Union Pacific Railroad,
    which traverse the valley.''',
    '''At the base of Fossil Butte are the bright
    red, purple, yellow and gray beds of the Wasatch
    Formation. Eroded portions of these horizontal
    beds slope gradually upward from the valley floor
    and steepen abruptly. Overlying them and extending
    to the top of the butte are the much steeper
    buff-to-white beds of the Green River Formation,
    which are about 300 feet thick.''',
    '''The monument contains 8198 acres and protects
    a portion of the largest deposit of freshwater fish
    fossils in the world. The richest fossil fish deposits
    are found in multiple limestone layers, which lie some
    100 feet below the top of the butte. The fossils
    represent several varieties of perch, as well as
    other freshwater genera and herring similar to those
    in modern oceans. Other fish such as paddlefish,
    garpike and stingray are also present.'''
]

USERS = {
    "bob": "123",
    "ann": "pass123",
    "mike": "password123",
    "liz": "pass123",
}

SEPARATOR = "-" * 40



def is_titlecase(word: str) -> bool:
    # I want "Titlecase" to mean: first letter uppercase, rest lowercase.
    return word[:1].isupper() and word[1:].islower()

def analyze_text(text: str) -> tuple[int, int, int, int, int, int, dict[int, int]]:
    words: list[str] = []
    for raw in text.split():
        cleaned = raw
        if cleaned:
            words.append(cleaned)

    titlecase_count = 0
    uppercase_count = 0
    lowercase_count = 0
    numeric_strings: list[int] = []
    lengths: list[int] = []


    for w in words:
        if is_titlecase(w):
            titlecase_count += 1
        if w.isupper():
            uppercase_count += 1
        if w.islower():
            lowercase_count += 1
        if w.isdigit():
            numeric_strings.append(int(w))
        lengths.append(len(w))

    histogram: dict[int, int] = {}
    for ln in lengths:
        histogram[ln] = histogram.get(ln, 0) + 1


    histogram = dict(sorted(histogram.items()))
    return (
        len(words),
        titlecase_count,
        uppercase_count,
        lowercase_count,
        len(numeric_strings),
        sum(numeric_strings),
        histogram,
    )


def main() -> None:
    username = input("username:")
    password = input("password:")

    if username not in USERS or USERS[username] != password:
        print("unregistered user, terminating the program..")
        return

    print(SEPARATOR)
    print(f"Welcome to the app, {username}")
    print(f"We have {len(TEXTS)} texts to be analyzed.")
    print(SEPARATOR)

    choice_raw = input(f"Enter a number btw. 1 and {len(TEXTS)} to select: ")

    if not choice_raw.isdigit():
        print("Invalid input, terminating the program..")

        return

    choice = int(choice_raw)
    if choice < 1 or choice > len(TEXTS):
        print("Invalid number, terminating the program..")
        return

    # vybiram text podle cisla uzivatele
    (
        word_count,
        titlecase_count,
        uppercase_count,
        lowercase_count,
        numeric_count,
        numeric_sum,
        histogram,
    ) = analyze_text(TEXTS[choice - 1])



    print(SEPARATOR)
    print(f"There are {word_count} words in the selected text.")
    print(f"There are {titlecase_count} titlecase words.")
    print(f"There are {uppercase_count} uppercase words.")
    print(f"There are {lowercase_count} lowercase words.")
    print(f"There are {numeric_count} numeric strings.")
    print(f"The sum of all the numbers {numeric_sum}")
    print(SEPARATOR)

    print("LEN|  OCCURRENCES  |NR.")
    print(SEPARATOR)
    for ln, count in histogram.items():
        print(f"{ln:>3}|{'*' * count:<15} |{count}")


if __name__ == "__main__":
    main()

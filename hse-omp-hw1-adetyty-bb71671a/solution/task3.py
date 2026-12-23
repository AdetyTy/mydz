import sys


def parse_dictionary(path, dictionary):
    with open(path, encoding="utf-8") as source:
        for raw_line in source:
            line = raw_line.strip()
            if not line or "-" not in line:
                continue
            english, translations = line.split("-", 1)
            english = english.strip()
            for raw_translation in translations.split(","):
                translation = raw_translation.strip()
                if translation:
                    dictionary.setdefault(translation, set()).add(english)


def main():
    dictionary = {}
    for path in sys.argv[1:]:
        parse_dictionary(path, dictionary)
    for translation in sorted(dictionary):
        print(f"{translation} - {', '.join(sorted(dictionary[translation]))}")


if __name__ == "__main__":
    main()

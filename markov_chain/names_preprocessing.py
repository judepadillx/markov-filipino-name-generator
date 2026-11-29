import csv
import unicodedata


def load_filipino_names(file):
    names = []

    with open(file=file, mode="r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            name = row["Name"]
            names.append(name)

    return names


def deaccent_except_enye(text: str) -> str:
    # Decompose characters into base characters and combining marks
    nfd_text = unicodedata.normalize("NFD", text)

    result = []
    for i, char in enumerate(nfd_text):
        # Check if the character is a combining accent mark (category "Mn")
        if unicodedata.category(char) == "Mn":
            # Keep the combining tilde (\u0303) ONLY if it follows "n" or "N"
            if char == "\u0303" and i > 0 and nfd_text[i - 1] in ("n", "N"):
                result.append(char)
        else:
            result.append(char)

    # Recompose the characters back into standard forms (e.g., "n" + "~" -> "ñ")
    return unicodedata.normalize("NFC", "".join(result))


def clean_filipino_names(names):
    """Strips off whitespaces, deaccents and lowercases names"""
    cleaned_names = []

    for name in names:
        name = name.strip()

        if not name:
            continue

        name = name.lower()
        name = deaccent_except_enye(name)

        cleaned_names.append(name)

    return cleaned_names


def preprocess(file):
    # Load the list of Filipino names
    filipino_names = load_filipino_names(file)

    # Clean the list of Filipino Names
    filipino_names = clean_filipino_names(filipino_names)

    return filipino_names

"""Preprocess `.csv` file containing Filipino names.

Typical usage example:
```
    preprocess("./data/filipino_given_names.csv")
```
"""
import csv
import unicodedata


def load_filipino_names(file) -> list[str]:
    """Return an uncleaned list of Filipino name from file.

    Args:
        file (str | Path): A `.csv` file with a `Name` column for Filipino names.

    Returns:
        filipino_names (list[str]): A list of raw Filipino names.
    """
    filipino_names = []

    with open(file=file, mode="r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            name = row["Name"]
            filipino_names.append(name)

    return filipino_names


def deaccent_except_enye(text: str) -> str:
    """Return a deaccented string retaining the lettter enye.

    Args:
        text (str): The string to be deaccented.

    Returns:
        normalized_text (str): The deaccented version of `text`.
    """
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


def clean_filipino_names(filipino_names) -> list[str]:
    """Return a name lowercased, stripped, and with accents removed except ñ.

    Args:
        names (list[str]): The list of raw Filipino names.

    Returns:
        cleaned_filipino_names (list[str]): The cleaned version of `filipino_names`.
    """
    cleaned_filipino_names = []

    for name in filipino_names:
        name = name.strip()

        if not name:
            continue

        name = name.lower()
        name = deaccent_except_enye(name)

        cleaned_filipino_names.append(name)

    return cleaned_filipino_names


def preprocess(file) -> list[str]:
    """Return a normalized copy of Filipino names from the dataset.

    Args:
        file (str | Path): A path containing the dataset of Filipino names.

    Returns:
        filipino_names (list[str]): The normalized copy of Filipino names from the dataset
    """
    # Load the list of Filipino names
    filipino_names = load_filipino_names(file)

    # Clean the list of Filipino Names
    filipino_names = clean_filipino_names(filipino_names)

    return filipino_names

import csv
import unicodedata
from pathlib import Path

from markov_chain import MarkovChain

# Project Configuration
FILIPINO_GIVEN_NAMES_FILE_PATH = './data/filipino_given_names.csv'


def configure_run():
    k = input("Context length (2): ")
    k = int(k) if k.strip() else 2

    random_seed = input("Random seed (42): ")
    random_seed = int(random_seed) if random_seed.strip() else 42

    generate_count = input("No. names to generate (1): ")
    generate_count = int(generate_count) if generate_count.strip() else 1

    output_path = input("Output Path (/results/): ")
    output_path = Path(output_path) if output_path.strip() else None

    return k, random_seed, generate_count, output_path


def load_filipino_names():
    names = []

    with open(file=FILIPINO_GIVEN_NAMES_FILE_PATH, mode='r', encoding='utf-8-sig') as file:
        reader = csv.DictReader(file)

        for row in reader:
            name = row['Name']
            names.append(name)

    return names


def deaccent_except_enye(text: str) -> str:
    # Decompose characters into base characters and combining marks
    nfd_text = unicodedata.normalize("NFD", text)

    result = []
    for i, char in enumerate(nfd_text):
        # Check if the character is a combining accent mark (category 'Mn')
        if unicodedata.category(char) == "Mn":
            # Keep the combining tilde (\u0303) ONLY if it follows 'n' or 'N'
            if char == "\u0303" and i > 0 and nfd_text[i - 1] in ("n", "N"):
                result.append(char)
        else:
            result.append(char)

    # Recompose the characters back into standard forms (e.g., 'n' + '~' -> 'ñ')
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


def generate_names(markov_chain, generate_count):
    generated_name = []

    for _ in range(generate_count):
        name = markov_chain.generate()
        generated_name.append(name)

    return generated_name


def main():
    # Configure result
    k, random_seed, generate_count, output_path = configure_run()

    # Initialize Markov Chain
    markov_chain = MarkovChain(k, random_seed)

    # Load the list of Filipino names
    filipino_names = load_filipino_names()

    # Clean the list of Filipino Names
    filipino_names = clean_filipino_names(filipino_names)

    # Train Markov Chain
    markov_chain.train(filipino_names)

    # Generate names
    generated_names = generate_names(markov_chain)


if __name__ == "__main__":
    main()

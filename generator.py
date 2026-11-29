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


def deaccent(text) -> str:
    # Decompose characters into base letter + combining mark
    normalized = unicodedata.normalize('NFD', text)

    # Filter out non-spacing marks (diacritics)
    return ''.join(c for c in normalized if not unicodedata.combining(c))


def clean_filipino_names(names):
    """Deaccents and lowercases names"""
    cleaned_names = []

    for name in names:
        name = name.lower()
        name = deaccent(name)

        cleaned_names.append(name)

    return cleaned_names


def main():
    # Configure result
    k, random_seed, generate_count, output_path = configure_run()

    # Initialize Markov Chain
    markov_chain = MarkovChain(k, random_seed)

    # Load the list of Filipino names
    names = load_filipino_names()

    # Clean the list of Filipino Names
    names = clean_filipino_names(names)

    # Train Markov Chain
    markov_chain.train(names)

    for _ in range(generate_count):
        print(markov_chain.generate())


if __name__ == "__main__":
    main()

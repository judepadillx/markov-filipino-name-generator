import csv
import unicodedata
from pathlib import Path

from pyinputplus import inputInt, inputYesNo

from markov_chain import MarkovChain

# Project Configuration
FILIPINO_GIVEN_NAMES_FILE_PATH = "./data/filipino_given_names.csv"
OUTPUT_FOLDER_PATH = Path("./results")


def configure_run():
    k = inputInt("Context length: ", default=2, min=1)
    seed = inputInt("Random seed (None): ", default=42, blank=True)
    n = inputInt("No. names to generate: ", default=1, min=1)

    return k, seed, n


def load_filipino_names():
    names = []

    with open(file=FILIPINO_GIVEN_NAMES_FILE_PATH, mode="r", encoding="utf-8-sig") as file:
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


def generate_names(generate_count, markov_chain):
    generated_name = []

    for _ in range(generate_count):
        name = markov_chain.generate()
        generated_name.append(name)

    return generated_name


def configure_output_filepath(filename):
    if not OUTPUT_FOLDER_PATH.exists():
        OUTPUT_FOLDER_PATH.mkdir()

    output_filepath = OUTPUT_FOLDER_PATH / (filename + ".txt")

    if output_filepath.exists():
        print(f"\n'{output_filepath}' already exists.")
        should_overwrite = inputYesNo(
            "Would you like to overwrite it? [y/n] ") == 'yes'

        if should_overwrite:
            return output_filepath

        new_filename = input("New filename: ")
        output_filepath = configure_output_filepath(new_filename)

    return output_filepath


def save_result(generated_names, k, seed, n):
    output_filepath = configure_output_filepath(f"k{k}_seed{seed}_n{n}")

    with open(file=output_filepath, mode="w", encoding="utf-8") as file:
        file.write(f"SETTINGS\n")
        file.write(f"Random Seed = {seed}\n")
        file.write(f"k = {k}\n")
        file.write(f"No. of Generated Names = {n}\n\n")

        file.write(f"GENERATED NAMES\n")
        file.writelines(f"{name}\n" for name in generated_names)

        file.close()

    print(f"\nResult was saved to '{output_filepath}'")


def main():
    # Configure result
    k, seed, n = configure_run()

    # Initialize Markov Chain
    markov_chain = MarkovChain(k, seed)

    # Load the list of Filipino names
    filipino_names = load_filipino_names()

    # Clean the list of Filipino Names
    filipino_names = clean_filipino_names(filipino_names)

    # Train Markov Chain
    markov_chain.train(filipino_names)

    # Generate names
    generated_names = generate_names(n, markov_chain)

    # Save results
    save_result(generated_names, k, seed, n)


if __name__ == "__main__":
    main()

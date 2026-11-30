import csv
import unicodedata
from pathlib import Path

from pyinputplus import inputInt, inputYesNo

from markov_chain import MarkovChain
from markov_chain.preprocessor import preprocess

# Project Configuration
FILIPINO_GIVEN_NAMES_FILE_PATH = "./data/filipino_given_names.csv"
OUTPUT_FOLDER_PATH = Path("./results/generated_names")


def configure_run():
    k = inputInt("Context length: ", default=2, min=1)
    n = inputInt("No. of names to generate: ", default=1, min=1)
    seed = inputInt("Random seed (None): ", default=42, blank=True)

    return k, n, seed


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
        file.write(f"Context Length = {k}\n")
        file.write(f"No. of Generated Names = {n}\n")
        file.write(f"Random Seed = {seed if seed else "None"}\n\n")

        file.write(f"GENERATED NAMES\n")
        file.writelines(f"{name}\n" for name in generated_names)

        file.close()

    print(f"\nResult was saved to '{output_filepath}'")


def main():
    # Configure run
    k, n, seed = configure_run()

    # Load the list of Filipino names
    filipino_names = preprocess(FILIPINO_GIVEN_NAMES_FILE_PATH)

    # Initialize Markov Chain
    markov_chain = MarkovChain(k, seed)

    # Train Markov Chain
    markov_chain.train(filipino_names)

    # Generate names
    generated_names = markov_chain.generate_names(n)

    # Save results
    save_result(generated_names, k, seed, n)


if __name__ == "__main__":
    main()

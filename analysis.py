from markov_chain import MarkovChain, preprocess

# Analysis Configuration
FILIPINO_NAMES_DATA_FILEPATH = "./data/filipino_given_names.csv"
N = 1000
MODELS_COUNT = 8
SEEDS = [42, 21, 19, 47, 101]


def compute_copy_rate(generated_names, filipino_names):
    copy_count = 0

    for name in generated_names:
        if name in filipino_names:
            copy_count += 1

    return copy_count/len(generated_names)


def main():
    # Load normalized Filipino Names
    filipino_names = preprocess(FILIPINO_NAMES_DATA_FILEPATH)

    # Initialize MODELS_COUNT by SEED_COUNT models matrix
    models_matrix = []

    # Initialize model entries
    for k in range(1, MODELS_COUNT+1):
        model_column = []

        for seed in SEEDS:
            model_column.append(MarkovChain(k, seed))

        models_matrix.append(model_column)

    # Train each model
    for model_column in models_matrix:
        for model_entry in model_column:
            model_entry.train(filipino_names)

    # Initialize MODELS_COUNT by SEED_COUNT generated names matrix
    generated_names_matrix = []

    for model_column in models_matrix:
        generated_name_column = []

        for model_entry in model_column:
            generated_name_column.append(model_entry.generate_names(N))

        generated_names_matrix.append(generated_name_column)

    # Analyze copy rate
    print(f"k ", end="")

    for i in range(len(SEEDS)):
        print(f"| seed {i+1} ", end="")

    print("| avg")

    for i, generated_names_column in enumerate(generated_names_matrix):
        print(f"{i+1} ", end="")

        cumulative_copy_rate = 0
        for generated_names_entry in generated_names_column:
            copy_rate = compute_copy_rate(
                generated_names_entry, filipino_names)

            cumulative_copy_rate += copy_rate

            print(f"| {copy_rate*100:>5.1f}% ", end="")

        print(f"| {cumulative_copy_rate/len(SEEDS)*100:>5.1f}% ")


if __name__ == "__main__":
    main()

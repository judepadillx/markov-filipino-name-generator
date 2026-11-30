def compute_copy_rate(generated_names, filipino_names):
    copy_count = 0

    for name in generated_names:
        if name in filipino_names:
            copy_count += 1

    return copy_count/len(generated_names)

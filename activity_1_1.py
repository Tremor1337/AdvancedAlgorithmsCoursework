from collections import defaultdict
from pathlib import Path
import time


DATASET_FOLDER = Path("Dataset")
INPUT_FILE = DATASET_FOLDER / "activity_1_1_numbers.txt"
OUTPUT_FILE = "activity_1_1_output.txt"


def number_stream(file_path):
    """
    Reads numbers one by one from the input file.
    This is memory friendly because it does not load the whole file at once.
    """
    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            for value in line.split():
                yield int(value)


def count_occurrences(file_path):
    """
    First pass:
    Count total occurrences of each number.
    """
    counts = defaultdict(int)

    for number in number_stream(file_path):
        counts[number] += 1

    return counts


def calculate_target_occurrences(counts):
    """
    Calculates which occurrence of each number should be kept.

    Rule:
    Odd count  -> keep middle occurrence
    Even count -> keep right-side middle occurrence

    Formula:
    target = count // 2 + 1
    """
    target_occurrences = {}

    for number, total_count in counts.items():
        target_occurrences[number] = total_count // 2 + 1

    return target_occurrences


def remove_duplicates_with_middle_rule(input_file, output_file):
    """
    Second pass:
    Keep only the required occurrence of each number.
    The original order of the retained values is preserved.
    """
    counts = count_occurrences(input_file)
    target_occurrences = calculate_target_occurrences(counts)

    seen_so_far = defaultdict(int)
    result = []

    for number in number_stream(input_file):
        seen_so_far[number] += 1

        if seen_so_far[number] == target_occurrences[number]:
            result.append(number)

    with open(output_file, "w", encoding="utf-8") as file:
        file.write(" ".join(map(str, result)))

    return result, counts


def main():
    if not INPUT_FILE.exists():
        print(f"Error: Cannot find input file: {INPUT_FILE}")
        print("Check that the Dataset folder contains activity_1_1_numbers.txt")
        return

    start_time = time.time()

    result, counts = remove_duplicates_with_middle_rule(INPUT_FILE, OUTPUT_FILE)

    end_time = time.time()

    print("Activity 1.1 completed successfully.")
    print(f"Input file: {INPUT_FILE}")
    print(f"Output file: {OUTPUT_FILE}")
    print(f"Unique numbers in output: {len(result)}")
    print(f"Different numbers found: {len(counts)}")
    print(f"Execution time: {end_time - start_time:.4f} seconds")
    print()
    print("First 30 output numbers:")
    print(result[:30])


if __name__ == "__main__":
    main()
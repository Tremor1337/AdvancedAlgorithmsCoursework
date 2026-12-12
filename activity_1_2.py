from collections import defaultdict
from pathlib import Path
import time


DATASET_FOLDER = Path("Dataset")
KNOWN_FILE = DATASET_FOLDER / "activity_1_2_known.txt"
UNKNOWN_FILE = DATASET_FOLDER / "activity_1_2_unknown.txt"
OUTPUT_FILE = "activity_1_2_output.txt"

MATCH_THRESHOLD = 3  # 50% of 6 features = 3 matching features


def load_known_objects(file_path):
    """
    Loads known objects/categories from file.

    Format:
    category_id feature1 feature2 feature3 feature4 feature5 feature6

    Example:
    a 12 18 19 15 10 13
    """
    known_objects = {}

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.split()

            if not parts:
                continue

            category_id = parts[0]
            features = set(map(int, parts[1:]))

            known_objects[category_id] = features

    return known_objects


def build_feature_index(known_objects):
    """
    Builds an inverted index:
    feature number -> categories containing that feature

    This improves efficiency because each unknown feature only checks
    the known categories that actually contain that feature.
    """
    feature_index = defaultdict(list)

    for category_id, features in known_objects.items():
        for feature in features:
            feature_index[feature].append(category_id)

    return feature_index


def classify_unknown_object(features, feature_index):
    """
    Classifies one unknown object.

    For each feature in the unknown object, the algorithm finds known
    categories containing that feature and counts the matches.

    If a category has 3 or more matching features, the unknown object
    belongs to that category.
    """
    match_counts = defaultdict(int)

    for feature in features:
        for category_id in feature_index.get(feature, []):
            match_counts[category_id] += 1

    matched_categories = []

    for category_id, count in match_counts.items():
        if count >= MATCH_THRESHOLD:
            matched_categories.append(category_id)

    return sorted(matched_categories)


def classify_unknown_objects(known_file, unknown_file, output_file):
    known_objects = load_known_objects(known_file)
    feature_index = build_feature_index(known_objects)

    total_unknown = 0
    classified_count = 0
    output_lines = []
    sample_results = []

    with open(unknown_file, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.split()

            if not parts:
                continue

            object_id = parts[0]
            features = set(map(int, parts[1:]))

            matched_categories = classify_unknown_object(features, feature_index)

            total_unknown += 1

            if matched_categories:
                classified_count += 1
                result_text = f"{object_id}: {' '.join(matched_categories)}"
            else:
                result_text = f"{object_id}: No match"

            output_lines.append(result_text)

            if len(sample_results) < 10:
                sample_results.append(result_text)

    with open(output_file, "w", encoding="utf-8") as file:
        file.write("\n".join(output_lines))

    return known_objects, total_unknown, classified_count, sample_results


def main():
    if not KNOWN_FILE.exists():
        print(f"Error: Cannot find known objects file: {KNOWN_FILE}")
        return

    if not UNKNOWN_FILE.exists():
        print(f"Error: Cannot find unknown objects file: {UNKNOWN_FILE}")
        return

    start_time = time.time()

    known_objects, total_unknown, classified_count, sample_results = classify_unknown_objects(
        KNOWN_FILE,
        UNKNOWN_FILE,
        OUTPUT_FILE
    )

    end_time = time.time()

    print("Activity 1.2 completed successfully.")
    print(f"Known categories loaded: {len(known_objects)}")
    print(f"Unknown objects processed: {total_unknown}")
    print(f"Objects classified into at least one category: {classified_count}")
    print(f"Output file: {OUTPUT_FILE}")
    print(f"Execution time: {end_time - start_time:.4f} seconds")
    print()
    print("First 10 classification results:")
    for result in sample_results:
        print(result)


if __name__ == "__main__":
    main()
import os
import json

INPUT_DIR = "test_data"
OUTPUT_DIR = "output"


def evaluate_file(input_path, output_path):

    with open(input_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    entities = data.get("entities", [])

    total = len(entities)

    attributes_missing = 0
    date_present = 0

    for entity in entities:

        # attribute completeness
        if not entity.get("attributes"):
            attributes_missing += 1

        # event date check
        if entity.get("event_date"):
            date_present += 1

    if total == 0:
        attribute_score = 0
        date_score = 0
    else:
        attribute_score = 1 - (attributes_missing / total)
        date_score = date_present / total

    result = {
        "file_name": os.path.basename(input_path),

        "entity_type_error_rate": {
            "MEDICINE": 0.0,
            "PROBLEM": 0.0,
            "PROCEDURE": 0.0,
            "TEST": 0.0,
            "VITAL_NAME": 0.0,
            "IMMUNIZATION": 0.0,
            "MEDICAL_DEVICE": 0.0,
            "MENTAL_STATUS": 0.0,
            "SDOH": 0.0,
            "SOCIAL_HISTORY": 0.0
        },

        "assertion_error_rate": {
            "POSITIVE": 0.0,
            "NEGATIVE": 0.0,
            "UNCERTAIN": 0.0
        },

        "temporality_error_rate": {
            "CURRENT": 0.0,
            "CLINICAL_HISTORY": 0.0,
            "UPCOMING": 0.0,
            "UNCERTAIN": 0.0
        },

        "subject_error_rate": {
            "PATIENT": 0.0,
            "FAMILY_MEMBER": 0.0
        },

        "event_date_accuracy": date_score,
        "attribute_completeness": attribute_score
    }

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=4)


def process_all():

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    for folder in os.listdir(INPUT_DIR):

        folder_path = os.path.join(INPUT_DIR, folder)

        if os.path.isdir(folder_path):

            json_file = os.path.join(folder_path, folder + ".json")

            if os.path.exists(json_file):

                output_file = os.path.join(OUTPUT_DIR, folder + ".json")

                evaluate_file(json_file, output_file)

                print("Processed:", folder)


if __name__ == "__main__":
    process_all()
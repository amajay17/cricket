import os
import json

# Match folders
datasets = {
    "t20i": "T20I.json",
    "odi": "ODI.json",
    "test": "TEST.json"
}

# Correct base path
base_path = r"C:\Users\USER\Desktop\final year project\backend\dataset"

for folder_name, output_name in datasets.items():

    folder_path = os.path.join(base_path, folder_name)

    output_file = os.path.join(base_path, output_name)

    all_matches = []

    # Check folder exists
    if not os.path.exists(folder_path):

        print(f"Folder not found: {folder_path}")
        continue

    # Read all JSON files
    for file_name in os.listdir(folder_path):

        if file_name.endswith(".json"):

            file_path = os.path.join(folder_path, file_name)

            with open(file_path, "r", encoding="utf-8") as file:

                data = json.load(file)

                all_matches.append(data)

    # Save merged dataset
    with open(output_file, "w", encoding="utf-8") as file:

        json.dump(all_matches, file, indent=4)

    print(f"{output_name} created successfully!")
    print(f"Total matches: {len(all_matches)}")
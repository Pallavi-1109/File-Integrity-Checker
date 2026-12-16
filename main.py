
import hashlib
import os

def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for data in iter(lambda: file.read(4096), b""):
            sha256.update(data)

    return sha256.hexdigest()


file_path = input("Enter the file path: ")
baseline_file = "baseline_hash.txt"

if os.path.isfile(file_path):

    current_hash = calculate_hash(file_path)

    if os.path.exists(baseline_file):

        with open(baseline_file, "r") as file:
            original_hash = file.read().strip()

        if current_hash == original_hash:
            print("\nFile Status: SAFE")
            print("No changes detected.")

        else:
            print("\nWARNING: FILE MODIFIED!")
            print("File integrity has changed.")

    else:
        with open(baseline_file, "w") as file:
            file.write(current_hash)

        print("\nBaseline hash saved successfully!")
        print("Future changes can now be detected.")

else:
    print("File not found!")


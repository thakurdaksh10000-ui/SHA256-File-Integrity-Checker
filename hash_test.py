import hashlib

files = [
    "test_folder/files1.txt",
    "test_folder/files2.txt",
    "test_folder/files3.txt",
    "test_folder/files4.txt",
    "test_folder/files5.txt"
]

for file_path in files:
    try:
        with open(file_path, "rb") as file:
            content = file.read()

        file_hash = hashlib.sha256(content).hexdigest()

        print("File:", file_path)
        print("Content:", content)
        print("SHA-256:", file_hash)
        print("-" * 60)

    except OSError as error:
        print("Error:", error)

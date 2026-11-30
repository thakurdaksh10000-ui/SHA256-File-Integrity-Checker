print("SHA-256 PROGRAM STARTED")
import hashlib
from pathlib import Path


def hash_file(file_path):
    """Calculate the SHA-256 hash of a file."""

    sha256 = hashlib.sha256()
    print("Reading:",file_path)

    try:
        with open(file_path, "rb") as file:
            while True:
                chunk = file.read(4096)
                print("Bytes read:", len(chunk))

                if not chunk:
                    break

                sha256.update(chunk)

        return sha256.hexdigest()

    except OSError as error:
        print(f"Could not read {file_path.name}: {error}")
        return None


def scan_folder(folder_path):
    """Calculate hashes for files in the test folder."""

    if not folder_path.is_dir():
        print(f"Error: Folder not found: {folder_path}")
        return None

    file_hashes = {}

    try:
        files = sorted(folder_path.iterdir())
    except OSError as error:
        print(f"Could not open folder: {error}")
        return None

    print("\n===== FILE HASHES =====\n")

    for file_path in files:
        try:
            if not file_path.is_file():
                continue
        except OSError as error:
            print(f"Could not check {file_path.name}: {error}")
            file_hashes[file_path.name] = None
            continue

        file_hash = hash_file(file_path)
        file_hashes[file_path.name] = file_hash

        if file_hash is not None:
            print(f"File: {file_path.name}")
            print(f"SHA-256: {file_hash}\n")

    return file_hashes


def compare_hashes(old_hashes, new_hashes):
    """Compare two sets of file hashes."""

    print("\n===== FILE INTEGRITY REPORT =====\n")

    all_files = sorted(set(old_hashes) | set(new_hashes))

    if not all_files:
        print("No files found to compare.")
        return

    for filename in all_files:

        if filename not in old_hashes:
            print(f"[NEW FILE] {filename}")

        elif filename not in new_hashes:
            print(f"[MISSING FILE] {filename}")

        elif old_hashes[filename] is None or new_hashes[filename] is None:
            print(f"[UNABLE TO COMPARE] {filename}")

        elif old_hashes[filename] != new_hashes[filename]:
            print(f"[CHANGED] {filename}")

        else:
            print(f"[UNCHANGED] {filename}")


if __name__ == "__main__":

    # Find test_folder beside this Python script
    project_folder = Path(__file__).resolve().parent
    test_folder = project_folder / "test_folder"

    print("FIRST SCAN: Recording original hashes")

    original_hashes = scan_folder(test_folder)

    if original_hashes is None:
        raise SystemExit(1)

    input(
        "\nChange one character in a test file, save it, "
        "and press Enter to scan again..."
    )

    print("\nSECOND SCAN: Checking for changes")

    new_hashes = scan_folder(test_folder)

    if new_hashes is not None:
        compare_hashes(original_hashes, new_hashes)
    else:
        print("Comparison stopped because the folder could not be scanned.")

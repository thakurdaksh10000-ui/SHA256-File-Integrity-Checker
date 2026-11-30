#SHA-256 File Integrity Checker 🔐
A Python-based tool that checks file integrity using SHA-256 hashing. It helps identify whether files have been modified by comparing their original and updated hash values.

#About the Project
This project demonstrates how cryptographic hashing can be used to monitor file integrity. It scans files inside a test folder, generates SHA-256 hashes, and compares them to detect changes.

#Features
*Generates SHA-256 hashes for files.

*Reads files in 4096-byte chunks.

*Detects modified and unchanged files.

*Identifies new and missing files.

*Handles file-reading errors.

*Uses a dedicated test folder for safe testing.

#Technologies Used
*Python

*hashlib

*pathlib

#Project Structure
SHA256-File-Integrity-Checker/
│
├── test_folder/
│   ├── file1.txt
│   ├── file2.txt
│   ├── file3.txt
│   ├── file4.txt
│   └── file5.txt
│
├── hash_checker.py
└── README.md
#How to Run
*Install Python 3.

*Clone or download this repository.

*Open the project folder in VS Code.

*Open the terminal.

*Run:

python hash_checker.py

*When prompted, modify a character in one of the test files, save it, and press Enter.

*Check the integrity report to see which files changed.

#How It Works
*The program uses Python's hashlib library to generate SHA-256 hashes.

*It reads each file in binary mode, processes its contents in chunks, and generates a hexadecimal hash value.

*During the second scan, it compares the new hashes with the original hashes to identify changes.

#Purpose
To understand the practical use of cryptographic hashing and how file integrity monitoring helps identify unexpected modifications.

#Ethical Use
This tool is intended for monitoring files in your own test folder or files you have explicit permission to access. Scanning or attacking systems without authorization may be illegal. Always use this project responsibly.

Built with Python | Learning through practical projects


🔐 SHA-256 File Integrity Checker
<p align="center"> **A Python-Based Cybersecurity Project**

Monitor files, calculate SHA-256 hashes, and detect unexpected changes.

</p>

🚀 About the Project
The SHA-256 File Integrity Checker is a beginner-friendly cybersecurity tool developed using Python.

It uses the SHA-256 cryptographic hashing algorithm to calculate unique hash values for files and compare them across two scans.

If a file is modified, the program can identify the change by comparing its original and updated hash values.

This project demonstrates an important cybersecurity concept: File Integrity Monitoring (FIM).

✨ Key Features
🔒 SHA-256 Hashing: Generates SHA-256 hashes for files.

📁 Folder Scanning: Scans files inside a selected test folder.

🔍 Change Detection: Identifies modified files.

✅ Integrity Verification: Identifies files that remain unchanged.

🛡️ Error Handling: Handles missing or unreadable files.

⚡ Efficient Processing: Reads files in 4096-byte chunks.

🛠️ Technologies Used
Technology	Purpose
Python	Main programming language
hashlib	SHA-256 hash generation
pathlib	File and folder path handling
VS Code	Development environment
GitHub	Project hosting and version control
📂 Project Structure
SHA256-File-Integrity-Checker/
│
├── test_folder/
│   ├── files1.txt
│   ├── files2.txt
│   ├── files3.txt
│   ├── files4.txt
│   └── files5.txt
│
├── hash_checker.py
├── hash_test.py
├── README.md
└── .gitignore
💻 Getting Started
1. Clone the repository
Open your terminal and run:

git clone YOUR_GITHUB_REPOSITORY_URL
Replace YOUR_GITHUB_REPOSITORY_URL with your actual GitHub repository URL.

2. Open the project folder
cd SHA256-File-Integrity-Checker
3. Make sure Python is installed
Check your Python version:

python --version
No external Python packages are required. The project uses Python's built-in libraries.

▶️ How to Run
Run the main program:

python hash_checker.py
The program will:

Scan the files inside test_folder.

Calculate and display their original SHA-256 hashes.

Ask you to modify a file.

Wait for you to save the modified file and press Enter.

Scan the folder again.

Compare the original and updated hashes.

Display the integrity report.

📊 Example Output
===== FILE HASHES =====

File: files1.txt
SHA-256: [SHA-256 hash value]

File: files2.txt
SHA-256: [SHA-256 hash value]

===== FILE INTEGRITY REPORT =====

[CHANGED] files1.txt
[UNCHANGED] files2.txt
[UNCHANGED] files3.txt
[UNCHANGED] files4.txt
[UNCHANGED] files5.txt
Note: The example above illustrates the expected report format.

🧪 How to Test the Project
Open any text file inside test_folder.

Change a word or add a few characters.

Save the file.

Run hash_checker.py.

Compare the results from the first and second scans.

Expected result: The modified file should show [CHANGED], while files that were not modified should show [UNCHANGED].

🧠 What I Learned
Through this project, I practised:

Understanding cryptographic hashing.

Using SHA-256 with Python.

Reading files in binary mode.

Processing files in chunks.

Comparing hash values to detect changes.

Handling file-related errors.

Understanding the importance of file integrity in cybersecurity.

🎯 Project Objective
The main objective is to understand how cryptographic hashing can help detect file modifications and support basic file integrity monitoring.

⚖️ Ethical Use & Disclaimer
This tool is designed for educational purposes and for monitoring files in folders that you own or have explicit permission to access.

Scanning or attempting to access systems, folders, or files without authorization may be illegal.

Always follow applicable laws and cybersecurity ethics.

👨‍💻 Author
Cybersecurity Intern | Python Beginner | Aspiring Cybersecurity Professional

Built with 💙 using Python as part of a cybersecurity learning project.

⭐ If you find this project interesting, feel free to explore the code and learn how SHA-256 file integrity checking works!

Thank you for visiting my project!





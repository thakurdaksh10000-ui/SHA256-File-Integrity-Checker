# 🔐 SHA-256 FILE INTEGRITY CHECKER

<h3 align="center">🛡️ A Python-Based Cybersecurity Project</h3>

<p align="center">
  <b>Detect File Modifications. Verify Integrity. Strengthen Security.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Security-File%20Integrity-red?style=for-the-badge&logo=hackthebox&logoColor=white" />
  <img src="https://img.shields.io/badge/Algorithm-SHA--256-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Status-Completed-success?style=for-the-badge" />
</p>

---

## 📌 ABOUT THE PROJECT

**SHA-256 File Integrity Checker** is a Python-based cybersecurity tool designed to monitor files and detect unauthorized or unexpected modifications.

The project uses the **SHA-256 cryptographic hashing algorithm** to generate unique hash values for files and compare them across multiple scans.

Whenever a file is modified, its hash value changes, allowing the program to identify potential integrity violations.

**Core Concept:** File Integrity Monitoring (FIM).

---

## ✨ KEY FEATURES

| Feature | Description |
|:---|:---|
| 🔐 SHA-256 Hashing | Generates secure SHA-256 hash values. |
| 📁 Folder Scanning | Scans files inside a selected directory. |
| 🔍 Change Detection | Identifies modified files through hash comparison. |
| ✅ Integrity Verification | Detects files that remain unchanged. |
| 🛡️ Error Handling | Handles missing and unreadable files. |
| ⚡ Efficient Processing | Reads files in 4096-byte chunks. |

---

## 🛠️ TECHNOLOGIES & TOOLS

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,vscode,github" />
</p>

| Technology | Purpose |
|:---|:---|
| Python | Main programming language |
| hashlib | SHA-256 hash generation |
| pathlib | File and directory handling |
| VS Code | Development environment |
| Git & GitHub | Version control and project hosting |

---

## 📂 PROJECT STRUCTURE

```text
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
```

---

## 🚀 INSTALLATION & SETUP

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/thakurdaksh10000-ui/SHA256-File-Integrity-Checker.git
```

### 2️⃣ Navigate to the Project Directory

```bash
cd SHA256-File-Integrity-Checker
```

### 3️⃣ Verify Python Installation

```bash
python --version
```

**Requirements:** Python 3.x

No external Python packages are required. The project uses Python's built-in libraries.

---

## ▶️ HOW TO RUN

Execute the main Python script:

```bash
python hash_checker.py
```

### ⚙️ Program Workflow

1. Scans all files inside `test_folder`.
2. Calculates their original SHA-256 hashes.
3. Asks the user to modify a file.
4. Waits for the user to save the changes.
5. Performs another folder scan.
6. Compares the original and updated hashes.
7. Generates a file integrity report.

---

## 📊 SAMPLE OUTPUT

```text
========== FILE HASHES ==========

File: files1.txt
SHA-256: [SHA-256 hash value]

File: files2.txt
SHA-256: [SHA-256 hash value]


====== FILE INTEGRITY REPORT ======

[CHANGED]     files1.txt
[UNCHANGED]   files2.txt
[UNCHANGED]   files3.txt
[UNCHANGED]   files4.txt
[UNCHANGED]   files5.txt

===================================
```

**Result:** Modified files are identified through changes in their SHA-256 hash values.

---

## 🧪 TESTING THE PROJECT

Follow these steps to test file integrity detection:

1. Open any file inside `test_folder`.
2. Modify its content.
3. Save the changes.
4. Execute `hash_checker.py`.
5. Observe the integrity report.

**Expected Results:**

- <code>[CHANGED]</code> — The file has been modified.
- <code>[UNCHANGED]</code> — The file remains unchanged.

---

## 🧠 WHAT I LEARNED

Working on this project helped me develop practical knowledge of:

- Cryptographic hashing and SHA-256.
- File handling using Python.
- Reading files in binary mode.
- Processing files using chunks.
- Comparing cryptographic hash values.
- Exception handling in Python.
- File Integrity Monitoring (FIM).
- Basic cybersecurity principles.

---

## 🎯 PROJECT OBJECTIVE

The primary objective of this project is to understand how cryptographic hashing can be used to verify file integrity and detect unexpected modifications.

It demonstrates a fundamental cybersecurity technique used in file monitoring and security auditing.

---

## ⚖️ ETHICAL USE & DISCLAIMER

This project is developed strictly for **educational and cybersecurity learning purposes**.

It should only be used to monitor files and directories that you own or have explicit permission to access.

**Always follow applicable laws, respect privacy, and practise responsible cybersecurity.**

---

## 👨‍💻 ABOUT THE AUTHOR

**Cybersecurity Intern | Python Beginner | Aspiring Cybersecurity Professional**

Passionate about learning cybersecurity, Python programming, and information security.

<p align="center">
  <b>💙 Built with Python | Driven by Cybersecurity</b>
</p>

---

<p align="center">
  ⭐ If you find this project interesting, consider giving it a star!
</p>

<p align="center">
  <b>Thanks for visiting my repository! 🚀</b>
</p>

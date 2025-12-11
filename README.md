PROJECT TITLE
Secure Password Storage & OTP Verification System using Vigenere Cipher & LCG

PROBLEM STATEMENT
In today's digital world, users often struggle with managing multiple passwords. A common unsafe practice is storing passwords in plain text files or notebooks, where anyone with physical or digital access can read them. Additionally, many simple applications or student projects require a login verification mechanism (OTP) but lack the infrastructure for SMS or email-based systems.

SOLUTION OVERVIEW
allowed characters: letters, numbers, @, and _ ONLY
This project provides a comprehensive mini-system that solves both issues:
1. Secure Storage: It allows users to "mask" (encrypt) their passwords using a classical cryptographic technique before writing them down or storing them in a file.
2. Verification: It generates and verifies 6-digit One-Time Passwords (OTPs) locally, simulating a secure login flow without external dependencies.
3. Validation: It enforces strict password policies to ensure users only create credentials that the system can safely handle.

CRYPTOGRAPHIC CONCEPTS USED

1. Vigenere Cipher (Symmetric Encryption)
How it is used:
The Vigenere Cipher is a polyalphabetic substitution cipher. Unlike a simple Caesar cipher that shifts every letter by the same amount, Vigenere uses a keyword to shift letters variably. In our project, we have enhanced this algorithm to treat the entire ASCII printable character set as our "alphabet".
- The User provides a Password (plaintext) and a Key.
- The system aligns the Key with the Password.
- Each character is shifted mathematically based on the corresponding key character's ASCII value.
This ensures that the stored password text is unreadable to anyone who does not know the specific Key.

2. Linear Congruential Generator (LCG) for OTP
How it is used:
LCG is a mathematical algorithm that yields a sequence of pseudo-randomized numbers. It is defined by the recurrence relation: X(n+1) = (a * X(n) + c) mod m.
- We use this to generate the 6-digit OTP.
- The "Seed" acts as the secret starting point.
- If the server and the user share the same seed (logic), they generate the same OTP, allowing for verification.
This demonstrates how mathematical unpredictability is used to secure access.

PROJECT FEATURES
- Secure Encryption: Masks passwords so they are safe to store.
- Persistence: Saves encrypted credentials to a local file (passwords.txt).
- OTP Verification: Generates and checks 6-digit codes.
- Strict Validation: Enforces passwords to only contain Alphanumeric characters, '@', and '_'.
- Strength Analysis: Provides feedback on password complexity.

TECH STACK
- Language: Python
- Interface: Streamlit (GUI) and Standard CLI
- Logic: Custom implementation of Cipher and PRNG algorithms

HOW TO RUN THE PROJECT
Option 1: Graphical Interface (Recommended)
Command: streamlit run app.py

Option 2: Command Line Interface
Command: python main.py

import re
import math
import getpass

COMMON_PASSWORDS = [
    "password", "123456", "12345678", "admin",
    "qwerty", "letmein", "welcome", "india123"
]

def calculate_entropy(password):
    charset = 0

    if re.search(r"[a-z]", password):
        charset += 26
    if re.search(r"[A-Z]", password):
        charset += 26
    if re.search(r"[0-9]", password):
        charset += 10
    if re.search(r"[!@#$%^&*()_+=\-{}\[\]:;\"'<>,.?/]", password):
        charset += 32

    if charset == 0:
        return 0

    entropy = len(password) * math.log2(charset)
    return round(entropy, 2)


def check_strength(password):
    score = 0
    feedback = []

    if password.lower() in COMMON_PASSWORDS:
        return "VERY WEAK", ["Password is too common"]

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Add numbers")

    if re.search(r"[!@#$%^&*()_+=\-{}\[\]:;\"'<>,.?/]", password):
        score += 1
    else:
        feedback.append("Add special characters")

    if score <= 2:
        strength = "WEAK"
    elif score <= 4:
        strength = "MEDIUM"
    else:
        strength = "STRONG"

    return strength, feedback


def main():
    print("=== Password Strength Checker (CLI) ===")
    password = getpass.getpass("Enter password: ")

    strength, feedback = check_strength(password)
    entropy = calculate_entropy(password)

    print("\n--- Result ---")
    print(f"Strength : {strength}")
    print(f"Entropy  : {entropy} bits")

    if feedback:
        print("\nSuggestions:")
        for f in feedback:
            print(f"- {f}")
    else:
        print("Good job! Your password is strong.")


if __name__ == "__main__":
    main()

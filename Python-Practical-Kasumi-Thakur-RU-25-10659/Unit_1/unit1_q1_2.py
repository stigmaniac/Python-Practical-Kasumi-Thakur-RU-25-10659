# Name: Kasumi Thakur
# Roll Number: RU-25-10659
# Unit: 1
# Question: 1.2 - Text Forensics & Password Policy Auditor

import re
import string

def mask_contact(text):
    # Mask email addresses and phone-like digit sequences.
    text = re.sub(r'\b([\w.+-])[A-Za-z0-9._%+-]*(@[\w.-]+\.[A-Za-z]{2,})',
                  r'\1***\2', text)
    return re.sub(r'\b\d{6,}\b', lambda m: "*" * (len(m.group()) - 2) + m.group()[-2:], text)

def password_audit(password):
    rules = {
        "At least 10 characters": len(password) >= 10,
        "Contains uppercase and lowercase": any(c.isupper() for c in password) and any(c.islower() for c in password),
        "Contains a digit": any(c.isdigit() for c in password),
        "Contains a special symbol": any(c in string.punctuation for c in password),
        "Contains no spaces": not any(c.isspace() for c in password)
    }
    return rules

def main():
    paragraph = input("Enter a multi-word paragraph: ")
    password = input("Enter a candidate password: ")

    words = re.findall(r"\b[\w']+\b", paragraph)
    sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]
    print("\n--- TEXT FORENSICS REPORT ---")
    print("Word count:", len(words))
    print("Sentence count:", len(sentences))
    print("Uppercase letters:", sum(c.isupper() for c in paragraph))
    print("Lowercase letters:", sum(c.islower() for c in paragraph))
    print("Digits:", sum(c.isdigit() for c in paragraph))
    print("Special symbols:", sum(not c.isalnum() and not c.isspace() for c in paragraph))
    print("Spaces:", sum(c.isspace() for c in paragraph))

    palindrome_words = [w for w in words if len(w) > 1 and w.lower() == w[::-1].lower()]
    print("Palindrome words:", palindrome_words or "None")
    print("Reversed words:", [w[::-1] for w in words])
    print("Masked preview:", mask_contact(paragraph[:160]))

    rules = password_audit(password)
    print("\n--- PASSWORD POLICY AUDIT ---")
    for rule, passed in rules.items():
        print(f"{rule}: {'PASS' if passed else 'FAIL'}")
    score = sum(rules.values())
    print(f"Password strength: {score}/5")
    if score == 5:
        print("Strength: Strong")
    elif score >= 3:
        print("Strength: Moderate")
    else:
        print("Strength: Weak")

if __name__ == "__main__":
    main()

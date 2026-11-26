# Only input, strings, lists, loops and conditions are used.
username = input("Enter username: ")
password = input("Enter password: ")

common_passwords = ["123456", "12345678", "qwerty", "12345", "password", "admin", "welcome"]
has_digit = False
has_upper = False
has_lower = False
has_special = False

for character in password:
    if character in "0123456789":
        has_digit = True
    if character in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        has_upper = True
    if character in "abcdefghijklmnopqrstuvwxyz":
        has_lower = True
    if character in "!@#$%*":
        has_special = True

checks = [
    len(password) >= 8,
    has_digit,
    has_upper and has_lower,
    has_special,
    password.lower() != username.lower(),
    password.lower() not in common_passwords
]
passed_reasons = [
    "Length is at least 8 characters.",
    "Contains an English digit (0-9).",
    "Contains both uppercase and lowercase English letters.",
    "Contains a special character (!@#$%*).",
    "Password differs from username, ignoring case.",
    "Password is not in the common passwords list."
]
failed_reasons = [
    "Length must be at least 8 characters.",
    "Must contain at least one digit (0-9).",
    "Must contain both uppercase and lowercase letters.",
    "Must contain at least one special character (!@#$%*).",
    "Password must not be the same as username.",
    "Password is too common."
]
score = 0
for passed in checks:
    if passed:
        score += 1

if score <= 2:
    level = "Weak"
elif score <= 4:
    level = "Medium"
else:
    level = "Strong"

print("Password Strength:", str(score) + "/6")
print("Level:", level)
print("Checks:")
for index in range(6):
    if checks[index]:
        print(str(index + 1) + ". PASS: " + passed_reasons[index])
    else:
        print(str(index + 1) + ". FAIL: " + failed_reasons[index])

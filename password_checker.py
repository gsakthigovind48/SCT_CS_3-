
print("===== PASSWORD STRENGTH CHECKER =====")

password = input("Enter a sample password to check: ")

score = 0

if len(password) >= 8:
    print("✓ Length: At least 8 characters")
    score += 1
else:
    print("✗ Length: Less than 8 characters")

if any(char.isupper() for char in password):
    print("✓ Uppercase letter: Present")
    score += 1
else:
    print("✗ Uppercase letter: Missing")

if any(char.islower() for char in password):
    print("✓ Lowercase letter: Present")
    score += 1
else:
    print("✗ Lowercase letter: Missing")

if any(char.isdigit() for char in password):
    print("✓ Number: Present")
    score += 1
else:
    print("✗ Number: Missing")

if any(not char.isalnum() for char in password):
    print("✓ Special character: Present")
    score += 1
else:
    print("✗ Special character: Missing")

print("\nStrength Score:", score, "/ 5")

if score <= 2:
    print("Password Strength: WEAK")
elif score <= 4:
    print("Password Strength: MEDIUM")
else:
    print("Password Strength: STRONG")

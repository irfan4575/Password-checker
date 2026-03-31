import re

def check_password_strength(password):
    strength = 0

    # Length check
    if len(password) >= 8:
        strength += 1

    # Uppercase check
    if re.search(r"[A-Z]", password):
        strength += 1

    # Number check
    if re.search(r"[0-9]", password):
        strength += 1

    # Special character check
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        strength += 1

    # Result
    if strength == 4:
        return "Strong Password ✅"
    elif strength == 3:
        return "Medium Password ⚠️"
    else:
        return "Weak Password ❌"


# Main program
if __name__ == "__main__":
    password = input("Enter your password: ")
    result = check_password_strength(password)
    print(result)

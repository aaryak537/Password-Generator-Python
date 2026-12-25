import random
import string

def generate_password(length, use_upper, use_lower, use_digits, use_symbols):

    characters = ""

    if use_upper:
        characters += string.ascii_uppercase

    if use_lower:
        characters += string.ascii_lowercase

    if use_digits:
        characters += string.digits

    if use_symbols:
        characters += string.punctuation

    if not characters:
        print("\nError: Please select at least one character type.")
        return None

    if length <= 0:
        print("\nError: Password length must be greater than zero.")
        return None

    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def check_strength(password):

    if not password:
        return "Not Available"

    score = 0

    if len(password) >= 8:
        score += 1

    if len(password) >= 12:
        score += 1

    if any(c.isupper() for c in password):
        score += 1

    if any(c.islower() for c in password):
        score += 1

    if any(c.isdigit() for c in password):
        score += 1

    if any(c in string.punctuation for c in password):
        score += 1

    if score <= 2:
        return "WEAK"

    elif score <= 4:
        return "MEDIUM"

    else:
        return "STRONG"

def main():
    print("\n========================================")
    print("       RANDOM PASSWORD GENERATOR")
    print("========================================")

    while True:
        try:
            length = int(input("\nEnter password length: "))

            if length <= 0:
                print("Please enter a positive number.")
                continue

            use_upper = input("Include uppercase letters? (y/n): ").lower() == 'y'
            use_lower = input("Include lowercase letters? (y/n): ").lower() == 'y'
            use_digits = input("Include numbers? (y/n): ").lower() == 'y'
            use_symbols = input("Include special characters? (y/n): ").lower() == 'y'

            password = generate_password(
                length,
                use_upper,
                use_lower,
                use_digits,
                use_symbols
            )

            if password:

                strength = check_strength(password)

                print("\n----------------------------------------")
                print("Generated Password:", password)
                print("Password Strength:", strength)
                print("----------------------------------------")

            again = input("\nGenerate another password? (y/n): ").lower()

            if again != 'y':
                print("\nThank you for using Password Generator!")
                print("Goodbye!")
                break

        except ValueError:
            print("\nInvalid input! Please enter a valid number.")

if __name__ == "__main__":
    main()
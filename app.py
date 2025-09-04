import re

def check_password_strength(password):
    """
    Function to assess password strength based on:
    - Length
    - Uppercase letters
    - Lowercase letters
    - Numbers
    - Special characters
    """

    # Initialize score
    score = 0
    feedback = []

    # Check minimum length
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("❌ Password should be at least 8 characters long.")

    # Check uppercase letters
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("❌ Add at least one uppercase letter.")

    # Check lowercase letters
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("❌ Add at least one lowercase letter.")

    # Check numbers
    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("❌ Add at least one number.")

    # Check special characters
    if re.search(r"[@$!%*?&^#]", password):
        score += 1
    else:
        feedback.append("❌ Add at least one special character (@, $, !, %, *, ?, &, ^, #).")

    # Final assessment based on score
    if score == 5:
        strength = "🔒 Strong Password"
    elif score >= 3:
        strength = "⚠️ Medium Strength Password"
    else:
        strength = "❗ Weak Password"

    return strength, feedback


# Main program
if __name__ == "__main__":
    print("=== PASSWORD STRENGTH CHECKER ===")
    password = input("Enter your password: ")
    strength, feedback = check_password_strength(password

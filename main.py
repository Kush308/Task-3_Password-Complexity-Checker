import re

def assess_password_strength(password):
    """Assess the strength of a password and provide feedback."""
    
    # Initialize variables
    length = len(password)
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = bool(re.search(r'[!@#$%^&*(),.?":{}|<>]', password))
    common_passwords = ['password', '123456', 'qwerty', 'letmein', 'welcome']
    
    # Calculate score
    score = 0
    
    # Length check
    if length >= 12:
        score += 3
    elif length >= 8:
        score += 2
    elif length >= 6:
        score += 1
    
    # Character diversity
    if has_upper:
        score += 1
    if has_lower:
        score += 1
    if has_digit:
        score += 1
    if has_special:
        score += 2
    
    # Deductions for common patterns
    if password.lower() in common_passwords:
        score = 0  # Immediately fail if it's a common password
    
    if re.search(r'(.)\1{2,}', password):  # Repeated characters like 'aaa'
        score -= 1
    
    if re.search(r'123|abc|qwerty', password.lower()):  # Common sequences
        score -= 1
    
    # Determine strength level
    if score <= 2:
        strength = "Very Weak"
    elif score <= 4:
        strength = "Weak"
    elif score <= 6:
        strength = "Moderate"
    elif score <= 8:
        strength = "Strong"
    else:
        strength = "Very Strong"
    
    # Prepare feedback
    feedback = []
    
    if length < 8:
        feedback.append("Password is too short (minimum 8 characters recommended).")
    else:
        feedback.append(f"Length: {length} characters (good).")
    
    if not has_upper:
        feedback.append("Add uppercase letters to strengthen your password.")
    if not has_lower:
        feedback.append("Add lowercase letters to strengthen your password.")
    if not has_digit:
        feedback.append("Add numbers to strengthen your password.")
    if not has_special:
        feedback.append("Add special characters (!@#$ etc.) to strengthen your password.")
    
    if password.lower() in common_passwords:
        feedback = ["This password is too common and easily guessable."]
    
    # Return results
    return {
        "password": password,
        "length": length,
        "has_upper": has_upper,
        "has_lower": has_lower,
        "has_digit": has_digit,
        "has_special": has_special,
        "strength": strength,
        "score": score,
        "feedback": feedback
    }

def display_results(results):
    """Display the assessment results in a user-friendly format."""
    print("\nPassword Strength Assessment")
    print("="*30)
    print(f"Password: {'*' * len(results['password'])}")
    print(f"Strength: {results['strength']} ({results['score']}/10)")
    print("\nFeedback:")
    for item in results['feedback']:
        print(f"- {item}")
    print("="*30)

def main():
    """Main function to run the password assessor."""
    print("Password Strength Checker")
    print("Enter a password to assess its strength (or 'quit' to exit):")
    
    while True:
        password = input("\nPassword: ")
        if password.lower() == 'quit':
            break
        
        results = assess_password_strength(password)
        display_results(results)

if __name__ == "__main__":
    main()
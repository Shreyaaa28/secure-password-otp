import re

def check_password_strength(password):
    """
    Analyzes password strength and validates allowed characters.
    Allowed: Alphanumeric + Common Symbols.
    """
    score = 0
    feedback = []
    
    # Define allowed characters: letters, numbers, @, and _ ONLY
    allowed_pattern = r'^[a-zA-Z0-9@_]*$'
    
    if not re.match(allowed_pattern, password):
        # Immediate fail if invalid characters provided
        return {
            "score": 0,
            "is_strong": False,
            "feedback": ["❌ Error: Invalid characters. Only letters, numbers, '@', and '_' are allowed."]
        }

    # Length Check
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("• Use at least 8 characters.")
        
    # Digit Check
    if any(char.isdigit() for char in password):
        score += 1
    else:
        feedback.append("• Add at least one number.")
        
    # Uppercase Check
    if any(char.isupper() for char in password):
        score += 1
    else:
        feedback.append("• Add uppercase letters.")
        
    # Special Character Check
    if any(not char.isalnum() for char in password):
        score += 1
    else:
        feedback.append("• Add special characters (!, @, #, etc).")
        
    if not password:
        score = 0
        feedback = ["• Enter a password."]

    return {
        "score": score,
        "is_strong": score >= 3,
        "feedback": feedback
    }

if __name__ == "__main__":
    test_pwds = ["GoodPass1!", "Bad\x00Pass", "NormalPass"]
    for p in test_pwds:
        res = check_password_strength(p)
        print(f"Pwd: {p} | Valid: {'Invalid' if 'Error' in str(res['feedback']) else 'Yes'} | Score: {res['score']}")

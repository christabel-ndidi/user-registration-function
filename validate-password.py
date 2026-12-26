import string
def validate_password(password):
    """Checks that the password is strong enough. It should include an uppercase letter, a lowercase letter, a number between 0-9, a special character, be greater than 8 characters and not contain spaces

    Args:
        password (str): The inputted password from the user.

    Returns:
        bool: True if the password passes the checks, False otherwise."""
    
    if " " in password:
        return False
    
    if len(password)<=8:
        return False
    
    if not any(char.isdigit() for char in password):
        return False
    
    if not any(char.isupper() for char in password):
        return False
    
    if not any(char.islower() for char in password):
        return False
    
    if not any(char in string.punctuation for char in password):
        return False
    
    return True
    
#checks
if __name__=="__main__":
    print(validate_password("Mard2024!"))
    print(validate_password("Mard 2024!"))
    print(validate_password("Mard1!"))
    print(validate_password("MardMard!"))
    print(validate_password("mard2024!"))
    print(validate_password("MARD2024!"))
    print(validate_password("Mard2024"))
    print(validate_password("Mard2024!!!"))
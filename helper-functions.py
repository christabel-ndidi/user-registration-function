import string
top_level_domains=['.org', '.net', '.edu', '.ac', '.uk', '.com']

def validate_name(name):
    """Checks that the name is greater than two characters and of string data type

    Args:
    name(str): The inputted name from the user

    Returns:
    bool: True if the name passed, False otherwise"""

    if type(name)==str and len(name.strip())>2:
        return True
    else:
        return False

def validate_email(email):
    """Checks that the email address is in a valid format, has a username greater than 1 character, an '@' symbol, and an allowed domain that is in the `top_level_domains` variable.

    Args:
    name(str): The inputted email from the user

    Returns:
    bool: True if the name passed, False otherwise"""

    #using early returns to avoid multiple else statements
    #early return means returning from a function as soon as you know the answer, instead of nesting everything inside if/else blocks

    if email.count("@")!=1:  
        return False    
    
    parts=email.split("@")   #isolates the username part from the domain part
    username=parts[0]
    domain_part=parts[1]

    if len(username)<=1:
        return False
    
    if not domain_part.endswith(tuple(top_level_domains)): #quick conversion because endswith does not accept lists
        return False
    
    
    return True
    
def validate_password(password):
    """Checks that the password is strong enough. It should include an uppercase letter, a lowercase letter, a number between 0-9, a special character, be greater than 8 characters and not contain spaces

    Args:
        password (str): The inputted password from the user.

    Returns:
        bool: True if the password passes the checks, False otherwise."""
    #early returns for simplicity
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
    print(validate_name("Mary"))
    print(validate_name("Samantha"))
    print(validate_name("Matilda"))
    print(validate_name("   "))
    print(validate_name(123))
    print(validate_name("Sa"))
    print(validate_email("nanagmail.com"))
    print(validate_email("nana@@gmail.com"))
    print(validate_email("c@gmail.com"))
    print(validate_email("@proton.com"))
    print(validate_email("nana@gmail.xyz"))
    print(validate_email("nana@gmail.com"))
    print(validate_email("nana@citadel.edu"))
    print(validate_email("nana@developer.org"))
    print(validate_password("Mard2024!"))
    print(validate_password("Mard 2024!"))
    print(validate_password("Mard1!"))
    print(validate_password("MardMard!"))
    print(validate_password("mard2024!"))
    print(validate_password("MARD2024!"))
    print(validate_password("Mard2024"))
    print(validate_password("Mard2024!!!"))
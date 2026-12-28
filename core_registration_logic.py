from helper_functions import validate_name, validate_email, validate_password

def validate_user(name, email, password):
    """Validates user details

    Args:
        name (str): Inputted name from user
        email (str): Inputted email from user
        password (str): Inputted password from user

    Returns:
    bool: True if all checks pass
    error: if a check fails"""
    
    #call helper functions
    validate_name(name)
    validate_email(email)
    validate_password(password)

    #validation_checks
    if not validate_name(name):
        raise ValueError("Please enter a valid name")
    
    if not validate_email(email):
        raise ValueError("Email is invalid. Please enter a valid email address")
   
    if not validate_password(password):
        raise ValueError("Password is too weak. Use more than 8 characters with at least an uppercase letter, a lowercase letter, a number, and a special character")

    return True

def register_user(name, email, password):
    """Registers user if their details are valid

    Args:
        name (str): Inputted name from user
        email (str): Inputted email from user
        password (str): Inputted password from user

    Returns:
        bool: False if validation fails
        dict: dictionary containing keys: name, email and password"""
    
    #registration logic
    try:
        validate_user(name,email,password)
        
    except ValueError:
        return False

    return {
                     "name": name,
                     "email": email,
                     "password": password
    }

#checks
if __name__=="__main__":
    print(register_user("Adaeze","adaeze@chachacha.com","Password1!"))
    print(register_user("A1","adaeze@chachacha.com","Password1!"))
    print(register_user("Adaeze","adaezechachacha.com","Password1!"))
    print(register_user("Adaeze","adaeze@chachacha.com","password1!"))

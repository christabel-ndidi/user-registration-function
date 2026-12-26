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
    
print(validate_name("Mary"))
print(validate_name("Samantha"))
print(validate_name("Matilda"))
print(validate_name("   "))
print(validate_name(123))
print(validate_name("Sa"))
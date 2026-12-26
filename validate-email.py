top_level_domains=['.org', '.net', '.edu', '.ac', '.uk', '.com']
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
    
    else:
        return True

#checks
if __name__=="__main__":
    print(validate_email("nanagmail.com"))
    print(validate_email("nana@@gmail.com"))
    print(validate_email("c@gmail.com"))
    print(validate_email("@proton.com"))
    print(validate_email("nana@gmail.xyz"))
    print(validate_email("nana@gmail.com"))
    print(validate_email("nana@citadel.edu"))
    print(validate_email("nana@developer.org"))

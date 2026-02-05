import re
import getpass
import sys
import hashlib

def check_length(password):
    return len(password) >= 12

def check_specials(password):
    return re.search("[^a-zA-Z0-9]", password)

def check_no_repeats(password):
    for current_char, next_char in zip(password, password[1:]):
        if current_char == next_char:
            return False
    return True

def check_login_mismatch(login, password):
    return login not in password

def verify_password(login, password):
    errors = []

    if not check_length(password):
        errors.append('The password is short')
    if not check_specials(password):
        errors.append("The password doesn't have specials")
    if not check_no_repeats(password):
        errors.append('The password has repeats')
    if not check_login_mismatch(login, password):
        errors.append('The password must not contain the login')    
    return errors

if __name__ == "__main__":
    login = input('Login: ')
    counter = 3
    while counter > 0:
        password = getpass.getpass('Password:')
        validation_errors = verify_password(login, password)
        counter-=1
        if validation_errors:
            print(f'Weak password: {", ".join(validation_errors)}\n You have {counter} attempts left')
            if counter == 0: 
                print("Access denied")
                sys.exit()  
        else:
            print('Strong password')
            break
    
hash_object = hashlib.sha256()
hash_object.update(password.encode())

hex_digest = hash_object.hexdigest()

#If we add such a mechanism to a real system, we need to use salt
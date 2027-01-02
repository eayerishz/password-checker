print ("Password:")
password = input()

def has_uppercase(password):
    for c in password:
        if c.isupper():
            return True
    return False

def has_lowercase(password):
    for c in password:
        if c.islower():
            return True
    return False

def has_digit(password):
    for c in password:
        if c.isdigit():
            return True
    return False

def has_symbol(password):
    for c in password:
        if not c.isalnum():
            return True
    return False

password_types = 0

if has_uppercase(password):
    password_types = password_types + 1

if has_lowercase(password):
    password_types = password_types + 1

if has_digit(password):
    password_types = password_types + 1

if has_symbol(password):
    password_types = password_types + 1

if len(password) < 8:
    print("rating: weak")
elif len(password) >= 14:
    print("rating: strong")
elif len(password) >= 12 and password_types >= 3:
    print("rating: strong")
else:
    print("rating: medium")

if len(password) < 8:
    print("reason: too short")

if not has_uppercase(password):
    print("reason: missing uppercase")

if not has_lowercase(password):
    print("reason: missing lowercase")

if not has_digit(password):
    print("reason: missing digit")

if not has_symbol(password):
    print("reason: missing symbol")
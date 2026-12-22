print ("Password:")
password = input()

if len(password) < 8:
    print("rating: weak")
    print("reason: too short")
else:
    print("rating: medium")

def has_uppercase(password):
    for c in password:
        if c.isupper():
            return True
    return False

if not has_uppercase(password):
    print("reason: missing uppercase")

def has_lowercase(password):
    for c in password:
        if c.islower():
            return True
    return False

if not has_lowercase(password):
    print("reason: missing lowercase")

def has_digit(password):
    for c in password:
        if c.isdigit():
            return True
    return False

if not has_digit(password):
    print("reason: missing digit")

def has_symbol(password):
    for c in password:
        if not c.isalnum():
            return True
    return False

if not has_symbol(password):
    print("reason: missing symbol")
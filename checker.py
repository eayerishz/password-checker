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
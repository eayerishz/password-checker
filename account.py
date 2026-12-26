def has_digit(password):
    for char in password:
        if char.isdigit():
            return True
        else:
            return False

password = input("New password: ")
if has_digit(password) == False:
    print("Rejected: " + password + " has no digit.")
else:
    print("Account created.")
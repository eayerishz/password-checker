print ("Password:")
password = input()

if len(password) < 8:
    print("rating: weak")
    print("reason: too short")
else:
    print("rating: medium")
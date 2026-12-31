password = input("Password: ")
if password.islower() or password.isupper() or (password.istitle() and password.isalnum()):
    print("Password is weak")
elif (password in ["@","#","$","%","^","&","*","!","."]) and password.istitle() and password.isalnum():
    print("Password is Moderate")
else: print("Password is Strong")
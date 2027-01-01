n = int(input("Enter a number: "))
if (0 < n < 11):
    print(f"{n} is Accepted")
else:
    while True:
        n = int(input(f"{n} not accepted.\nTry Again:"))
        if 0 < n < 11:
            break
    print(f"{n} Accepted")

while True:
    w = int(input("Enter the Width: "))
    h = int(input("Enter the Height: "))
    if w >= 3 and h >= 3:
        break
    else:
        print("Please Enter Width and Height atleast 3")
        continue

for i in range(w):
    print("#", end="")
print()
for i in range(h-2):
    print("#", end="")
    for j in range(w-2):
        print(" ", end="")
    print("#")
for i in range(w):
    print("#", end="")
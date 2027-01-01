n = int(input("Enter n: "))
for i in range(12):
    for j in range(12):
        print(f"{n}x{j+i+1}={n*(j+i+1)}", end="   ")
    print()

def main():
    size = int(input("Enter the size of Board: "))
    grid_maker(size)

def grid_maker(size):
    if size%2 == 0:
        n = int(size/2)
        for i in range(size):
            for j in range(n):
                print("XO", end="")
            print()
    else:
        n = int((size+1)/2)
        for i in range(size):
            for j in range(n):
                print("XO", end="")
            print("X")

if __name__ == "__main__":
    main()
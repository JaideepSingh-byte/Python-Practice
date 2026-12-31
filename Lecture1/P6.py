def main():
    print("Enter two positive integers: ")
    a = int(input())
    b = int(input())
    if is_multiple(a,b):
        print(f"{a} is cleanly divisible by {b}")
    else:
        print(f"{a} is not divisible by {b}")

def is_multiple(a,b):
    return a%b == 0

if __name__ == "__main__":
    main()
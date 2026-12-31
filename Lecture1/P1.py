def main():
    n = int(input("Enter an Integer: "))
    print(sign(n), end=" & ")
    print(parity(n))

def sign(n):
    if n > 0:
        return "Positive"
    elif n < 0:
        return "Negative"
    else: return "Zero"

def parity(n):
    if n%2 == 0:
        return "Even"
    else: return "Odd"
if __name__ == "__main__":
    main() 
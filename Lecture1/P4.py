def main():
    print("Enter the sides of Triangle")
    a = int(input())
    b = int(input())
    c = int(input())
    match valid(a,b,c):
        case False: print("Invalid input")
        case True: side(a,b,c) 

def valid(a,b,c):
    return a+b>c and b+c>a and a+c>b

def side(a,b,c):
    if a == b and b == c:
        return f"Equilateral"
    elif a == b or b == c or a == c:
        return f"Isosceles"
    else:
        return "Scalene"
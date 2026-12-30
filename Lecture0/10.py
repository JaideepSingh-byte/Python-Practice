#Multi-Step Geometry Pipeline: Build a program containing separate functions for computing the area of a circle, the perimeter of a circle, and formatting a summary string, passing return values between them without relying on global variables.
def main():
    radius = int(input("Radius: "))
    print(f"Area of the Circle is {area(radius):.2f} and the perimeter is {perimeter(radius):.2f}")

def area(radius):
    return 3.14*pow(radius, 2)

def perimeter(radius):
    return 2*3.14*radius

if __name__ == "__main__":
    main()
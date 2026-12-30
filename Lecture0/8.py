#Temperature Converter Functions: Write a program with a main function and two helper functions 
#that convert Celsius to Fahrenheit and Fahrenheit to Celsius, displaying both conversions rounded to one decimal place.
def main():
    temp = input("Enter the Temperature Here: ")
    if temp.endswith("C"):
        print(c_to_f(temp))
    elif temp.endswith("F"):
        print(f_to_c(temp))

def c_to_f(temp):
    temp = int(temp.replace("C", ""))
    return f"{(((9*temp)/5)+32):.1f}F"

def f_to_c(temp):
    temp = int(temp.replace("F", ""))
    return f"{((5*(temp-32))/9):.1f}C"

if __name__ == "__main__":
    main()
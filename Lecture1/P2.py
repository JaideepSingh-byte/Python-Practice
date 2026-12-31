def main():
    year = int(input("Enter year: "))
    print(check_year(year))

def check_year(year):
    if year%100 == 0 or year%4 == 0:
        return "Leap"
    else:
        return "Not Leap"

if __name__ == "__main__":
    main()
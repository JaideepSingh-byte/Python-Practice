weight = int(input("Weight: "))
des = input("Domestic or International Destination: ")
match des:
    case "Domestic": print(f"Cost: ${weight*10}")
    case "International": print(f"Cost: ${weight*15}")
    case _: print("Enter correct Destination")
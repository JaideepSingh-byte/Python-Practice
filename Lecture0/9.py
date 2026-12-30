#Configurable Badge Printer: Define a function that takes a person's name and an optional role 
#defaulting to "Attendee". Call it once using positional arguments and once using named arguments 
#to display formatted event badges.
def main():
    name = input("Name: ")
    role = input("Role: ")
    badge(name)
    badge(role="Helper", name=name)

def badge(name, role="Attendee"):
    print(name)
    print(role)

if __name__ == "__main__":
    main()
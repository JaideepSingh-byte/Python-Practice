#Clean Greeting:Prompt the user for their full name (which may contain extra leading/trailing spaces and inconsistent capitalization) and output a properly capitalized greeting on a single line.
name = input("Your Name: ").strip().title()
print(f"Hello {name} 🤗")
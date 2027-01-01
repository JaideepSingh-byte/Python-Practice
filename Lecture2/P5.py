prompt = input("Enter Here: ")
correct = str()
for char in prompt:
    if not char in ['A','E','I','O','U','a','e','i','o','u']:
        correct += char
print(correct)
hour = int(input("Hour: "))
if hour >= 24:
    hour = hour%24
if 4 <= hour < 12:
    print("Good Morning")
elif 12 <= hour < 17:
    print("Good Afternoon")
elif 17 <= hour < 22:
    print("Good Evening")
else:
    print("Good Night")
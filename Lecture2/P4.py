n = int(input("Enter: "))
pos = []
count = int(0)
while n!=0:
    if n>0:
        pos.append(n)
        count += 1
    n = int(input(f"Enter again: "))
print(f"The Positive Entries are: {pos}")
print(f"Number of Positive Entries: {count}")
total = int()
for p in pos:
    total += p
print(f"The total of Positive Entries are: {total}")
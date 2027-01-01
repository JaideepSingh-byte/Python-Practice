data = []
print("Enter student details: ")
index = int(1)
while True:
    try:
        print(index)
        student = {}
        student["name"] = input("    Name: ")
        student["major"] = input("    Is Major? ")
        advisor_chk = input("    Has Advisor? ")
        if advisor_chk in ["Yes", "yes" , "YES"]:
            student["advisor"] = input("    Name of Advisor: ")
        else: 
            student["advisor"] = None
    except EOFError :
        break
    else:
        data.append(student)
        index += 1
        continue
print("Unassigned")
index = int(0)
for student in data:
    if student["advisor"] == None:
        index += 1
        print(f"  {index}.")
        print(f"    Name: {student["name"]}")
        print(f"    Major: {student["major"]}")
        print(f"    Advisor: {student["advisor"]}")
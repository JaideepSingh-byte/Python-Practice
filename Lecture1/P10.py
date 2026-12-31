cmd, action = input("Give the command with action: ").strip().split(" ")
cmd = cmd.lower()
if action in ["on", "off", "On", "Off"]:
   print(f"The {cmd} is now {action}")
else:
   print("Invalid Action")
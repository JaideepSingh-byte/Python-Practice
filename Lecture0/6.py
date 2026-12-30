#Bill Splitter: Prompt for a total restaurant bill, a tip percentage, and the number of people sharing the bill. Output each person's exact share rounded and formatted to two decimal places with a currency symbol.
bill = int(input("Total Restaurant bill: $"))
tip = int(input("Tip (in percentage): "))
number = int(input("No. of People Sharing it: "))
total = bill*(1+(tip/100))
print(f"Share: {int(total/number)} or {total/number:.2f}")
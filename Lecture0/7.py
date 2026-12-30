#Large Budget Formatter: Prompt for two large whole numbers representing annual revenue and
#annual expenses. Output the net profit formatted with commas as thousands separators.
revenue = int(input("Annual Revenue: "))
expenses = int(input("Annual expenses: "))
if revenue >=0 and expenses >=0:
    if revenue > expenses and revenue >=0 and expenses >=0:
        print(f"Net Profit: {(revenue-expenses):,.3f}")
    else:
        print("The Company is in Loss😑")
else:
    print("Enter Proper Input")
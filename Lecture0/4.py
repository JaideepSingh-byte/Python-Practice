#Initials Extractor: Prompt the user for a two-word full name and output their initials in uppercase separated by periods (for example, ada lovelace becomes A.L.).
first, last = input("Full Name: ").strip().upper().split(" ")
print(f"{first[0]}.{last[0]}.")
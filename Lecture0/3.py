#Formatted Quote Box: Prompt for a quote and an author, then print the quote wrapped in literal double quotation marks, followed by a newline, a tab indent, and the author's name preceded by a dash.
quote = input("Quote: ")
author = input("author: ")
print(f'"{quote}"')
print(f"    ~{author}")
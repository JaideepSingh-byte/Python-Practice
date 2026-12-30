#Slug Generator: Prompt for a blog post title and convert it into a URL-friendly slug that is lowercase, trimmed of outer whitespace, and has every internal space replaced with a hyphen.
title = input("Enter the Title: ").strip().lower().replace(" ", "-")
print(title)

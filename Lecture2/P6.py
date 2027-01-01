txt = input("Enter line of text: ")
texts = []
texts = txt.split(" ")
letters = {}
for text1 in texts:
    k = int(0)
    for text2 in texts:
        if (text1 ==  text2) and text1.islower() and text2.islower():
            k += 1
    if not text1 in letters: 
        letters[text1] = k
    if k == 1:
        letters[text1] = "1"

for text in letters:
        print(f"The word '{text}' is counted '{letters[text]}' times.")
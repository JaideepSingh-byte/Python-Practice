def main():
    score = int(input("Score: "))
    print(check(score))

def check(s):
    if 0 <= s <= 100:
        if s > 90:
            return 'A'
        elif s > 80:
            return 'B'
        elif s > 70:
            return 'C'
        elif s > 60:
            return 'D'
        else:
            return 'F'
    else:
        return "Invalid score"
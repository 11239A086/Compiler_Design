s = input("Enter string: ")

letters = digits = spaces = others = 0

for ch in s:
    if ch.isalpha():
        letters += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        others += 1

print(letters, digits, spaces, others)
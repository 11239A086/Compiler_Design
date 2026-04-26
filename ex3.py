import keyword

word = input("Enter word: ")
if keyword.iskeyword(word):
    print("Keyword")
else:
    print("Not a keyword")
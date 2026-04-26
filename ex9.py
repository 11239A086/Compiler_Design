with open("test.txt", "r") as f:
    data = f.read()

print("Lines:", data.count('\n')+1)
print("Words:", len(data.split()))
print("Characters:", len(data))
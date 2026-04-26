import re

text = "a = b + 5"
tokens = re.findall(r'\w+|[=+]', text)

print(tokens)
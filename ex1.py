def check_string(s):
    if s.count('a') == s.count('b') and s[:s.count('a')] == 'a'*s.count('a') and s[s.count('a'):] == 'b'*s.count('b'):
        print("Valid string")
    else:
        print("Invalid string")

check_string("aaabbb")
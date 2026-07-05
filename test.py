


a = [[]] * 6
s = [[] for _ in range(6)]
print(a)
print(s)
a[0].append(67)
if a[0] == a[1]:
    print("true")


s[0].append(67)
if s[0] == s[1]:
    print("67")

print(a)
print(s)
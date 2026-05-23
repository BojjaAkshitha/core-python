s = input()
t = "AEIOUaeiou"
k = list(filter(lambda x: x not in t, s))
# k="".join(k)
print(k)
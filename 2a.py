##1
n=[[1,2],[3,4],[5,6]]
k=list(map(lambda x: (i+5 for i in x, n)))
print(k)





# s = input()
# t = "AEIOUaeiou"
# k = list(filter(lambda x: x not in t, s))
# # k="".join(k)
# print(k)
# import functools
# c=input()
# k=functools.reduce(lambda x,y: x+y,c)
# print(k)

# l = list(map(int, input().split(",")))
# k = list(map(id, l))
# print(k)



# import functools
# l = [5, 10, 15, 20, 25]
# sq = list(map(lambda x: x**2, l))
# print("Squared List:", sq)
# f = list(filter(lambda x: x % 5 == 0, sq))
# print("Filtered List:", f)
# s = functools.reduce(lambda x, y: x + y, f)
# print("Sum:", s)



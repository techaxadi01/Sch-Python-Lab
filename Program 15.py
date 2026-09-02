# Find Second Largest Element of the List

List = []
n = int(input("Enter the no. of Element(s) of the List :"))
print()

for i in range(0,n):
    x = int(input("Enter the Element(s):"))
    List.append(x)


List.sort()
print("Second Largest Element of the List is '%d'" %(List[-2]))

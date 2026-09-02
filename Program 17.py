# Find Frequency of Elements in a List

List = []
Ele = []
Fre = []
n = int(input("Enter the no. of Element(s) of the List :"))
print()

for i in range(0,n):
    x = int(input("Enter the Element(s):"))
    List.append(x)


for j in List:
    if j not in Ele:
        Count = List.count(j)
        Ele.append(j)
        Fre.append(Count)

print("Element",'\t\t',"Frequency")
for k in range(0,len(Ele)):
    print(Ele[k],'\t\t\t',Fre[k])

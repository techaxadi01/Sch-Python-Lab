# Move the -ve No. to Left of List

List = [-12,11,-13,-5,6,-7,5,-3,-6]
a = 0
Temp = ''

print("The List is '%a'" %(List))
print()

for i in range(0,len(List)):
    if List[i-a] < 0:
        Temp = List[i-a]
        List.pop(i-a)
        List.append(Temp)
        a += 1

print("List After Shifting is '%a'" %(List))

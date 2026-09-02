# Swap Multiple of 7 with Element next to it

List = [3,21,5,6,14,8,14,3]
i = a = 0

print("The List is '%a'" %(List))
print()

while i < len(List)-a:
    if List[i+a]%7 == 0:
        List[i+a],List[i+1+a] = List[i+1+a],List[i+a]
        a += 1
    i += 1

print("List After Swaping is '%a'" %(List))

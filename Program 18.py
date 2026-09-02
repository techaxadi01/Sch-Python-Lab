# Find Strings with 'A'

List = ['AUSHIM','LEENA','AKHTAR','HIBA','NISHANT','AMAR']
Count = 0

print("The List is '%a'" %(List))
print()

for i in List:
    if i[0] in ('aA'):
        Count += 1
        print(i)
        
print('Appearing',Count,'times')

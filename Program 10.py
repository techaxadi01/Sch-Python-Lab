# Generate the following Pattern
"""
1
1 2
1 2 3
1 2 3 4
:
:
1 2 3 4 5 ..... n
"""

Lmt = 10

for i in range(0,Lmt):
    for j in range(0,i):
        print((j+1),'',end='')
    print()

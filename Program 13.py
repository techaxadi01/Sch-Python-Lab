# Capitalize each Word in the Sentence

Str = input("Enter the String :")
CapStr = ''

for i in Str.split():
    CapStr += i.capitalize()+' '

print("Sentence with Each Word Capitalize =>  '%s'" %(CapStr))

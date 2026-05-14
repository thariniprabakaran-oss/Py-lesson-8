str = input("please enter your own string :")

str2 = ('')

for i in str:
    str2 = i+str2

print("\nThe original string = ", str)
print("\nThe reversed string = ", str2)
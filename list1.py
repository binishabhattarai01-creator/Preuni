fruits = ['kiwi','Cherry','Pine','Banana','Apple','Orange']

a=sorted(fruits)

print("Sorted array")
print(a)

for i in range(len(a)):
    a[i] = a[i].upper()

print(a)    

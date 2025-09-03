num1 = {1,2,3,4,7,9}
num2 = {2,4,5,6,7,8,9,0}

num3 = num1.union(num2)
print(num3)

num4 = num1.intersection(num2)
print(num4)

num1.intersection_update(num2)#element of num2 is added in num1
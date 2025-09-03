e=0
o=0

for j in range(50):
    if j%2==0:
        e = e + j
    else:
        o = o + j 

print("sum of even number: ", e)  
print("sum of odd number: ", o)
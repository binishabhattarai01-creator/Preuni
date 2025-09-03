name = "helloworld"
for x in name:
    print(x)

y=0
while y < 10:
    print(y)
    y+=1


while True:
    num  = int(input("enter any number press 5 to exit"))
    if num == 5:
        print("Breaking from loop")
        break
    print("the entered number", num)   
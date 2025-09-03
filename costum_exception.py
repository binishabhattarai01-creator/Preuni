x = int(input("enter your age"))

try: 
    if x > 100:
        raise Exception("Sorry, no number above 100")
    elif x==0:
        raise Exception("sorry, age is zero")
    print(f"my age is {x}")

except Exception as e:
    print(e)
    x=int(input("Re enter your age"))
    print(f"my age is {x}")
    
    

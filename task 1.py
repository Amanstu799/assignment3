def factorial(a):
    if a >1 :
        return a*factorial(a-1)
    else :
        return 1


a = int(input("enter the value: "))
print(f"factorial of {a} is {factorial(a)}")
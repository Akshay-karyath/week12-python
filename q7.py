def factorial(x):
    fact = 1
    for i in range(1,x+1):
        fact = fact * i 
    return fact 
num = 22
print("Factorial of",num,"is",factorial(num))    
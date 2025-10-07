def fibonacci(x):
    a,b = 0,1
    if x <= 0:
        print("Enter a positive number")
    elif x == 1:
        print(a)
    else:
        print("Fibonacci Series:")
        for i in range(x):
         print(a,end=" ") 
         a,b = b,a + b 
fibonacci(22)               
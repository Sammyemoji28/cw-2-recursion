
num = int(input("Enter a number to calculate: "))

def factorial(n):
    # - always put the condition to stop the loop first
    if n <= 1:
        return 1
    else:
        subVal = factorial(n - 1)
        result = subVal * n 
        return result

factorialVal = factorial(num)


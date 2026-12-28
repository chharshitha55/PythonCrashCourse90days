def prime(x):
    # logic
    if x<=1:
        return "not a prime number"
    for i in range(2,(x//2)+1):
        if(x%i==0):
            return "not a prime"
    else:
        return 'prime number'

n=int(input('enter number to be tested: '))
print(prime(n))
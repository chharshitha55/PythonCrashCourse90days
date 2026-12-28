a=[25,10.8,'hyd',True]
print('reversing list using indexed for loop')
for i in range(-1,-(len(a)+1),-1):
    print(a[i],i)
print('reversing list using for each loop')
for x in reversed(a):
    print(x)
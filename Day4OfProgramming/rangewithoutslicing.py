list=eval(input('enter list: '))
print('indexed for loop')
for i in range(2,5):
    print(list[i])
    
print('for each loop')
for i,x in enumerate(list):
    if 2<=i<=4:
        print(x)
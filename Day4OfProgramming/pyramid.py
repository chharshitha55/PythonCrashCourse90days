l=int(input('how many lines: '))
sp=l-1
for i in range(1,l+1):
    print((sp)*' ',(2*i-1)*'*')
    sp=sp-1
    
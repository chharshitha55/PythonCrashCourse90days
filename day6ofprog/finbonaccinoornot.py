inp=int(input('enter the value to be searched: '))
a=0
b=1
found=False

while a<=inp:
    if a==inp:
        found=True
        break
    a,b=b,a+b


if found:
    print('found')
else:
    print('not found')
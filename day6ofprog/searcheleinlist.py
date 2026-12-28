li=eval(input('enter any list: '))
while True:
    inp=eval(input('enter the element to be searched:'))
    for i in range(len(li)):
        if li[i]==inp:
            print('found at index',i)
            break
    else:
        print('not found')
    op=input('would you like to search for another element( y/n ): ')
    if op=='n' or op=='N':
        break
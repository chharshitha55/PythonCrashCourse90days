li=eval(input('enter any list'))

while True:
    ele=int(input('enter the ele to be searched: '))
    c=0
    for i in range(len(li)):
        if li[i]==ele:
            print(ele,'found at index',i)
            c+=1

    print('found', c, 'times')
    
    inp=input('would you like to search for another element:(y/n)?')
    if(inp=='n' or inp=='N'):
        break
        


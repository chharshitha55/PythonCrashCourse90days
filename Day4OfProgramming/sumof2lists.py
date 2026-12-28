l1=eval(input('enter 1st list: '))
l2=eval(input('enter 2nd list: '))

# l1=[10,20,15,18]
# l2=[30,40,35,12,100,200,300]
l3=[]

for i in range(len(l1)):
    l3.append(l1[i]+l2[i])
print(l3)

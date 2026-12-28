sum=counter=0
try:
    while True:
        x=eval(input('enter input (ctrl+z to stop) :'))
        sum+=x
        counter+=1
except EOFError:
    print('Average:  ',sum/counter)
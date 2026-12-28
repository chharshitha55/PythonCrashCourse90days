n=int(input('Enter number of terms: '))
print('Fibonacci Series')
first=0
print(first)
sec=1
print(sec)
next=first+sec
count=3
while(count<=n):
    print(next)
    first=sec
    sec=next
    next=first+sec
    count+=1
    
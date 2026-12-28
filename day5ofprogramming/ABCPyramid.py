# n=int(input('enter number of lines: '))
# for i in range(1,n+1):
#     charac=65
#     print(' '*(n-1),chr(charac)*(2*i-1))
#     charac+=1
#     n=n-1






n = int(input('enter number of lines: '))

for i in range(1, n+1):
    charac = 65
    print(' '*(n-i), end='')

    for j in range(1, i+1):
        print(chr(charac), end=' ')
        charac += 1

    print()

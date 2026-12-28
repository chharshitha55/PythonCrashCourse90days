matches=21
while(matches>0):
    l=int(input('how many matchsticks would you like to pick(1,2,3, or 4)? :'))
    if(l==1 or l==2 or l==3 or l==4):
        comppicks=5-l
        print('Computer picks',comppicks, 'matchsticks')
        matches=matches-5
    else:
        print('input must be between 1 and 4, reenter')
print('You have lost the game and computer wins')
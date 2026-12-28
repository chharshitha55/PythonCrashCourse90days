1# [12/9, 12:08 PM]         : #  Nested  List  demo  program  (Home  work)
# a = [[10 , 20 , 30 ,  40]  ,  [50 , 60 ,  70 , 80]  ,  [90 , 100 , 110 , 120] ]
# print(a)#[[10 , 20 , 30 ,  40]  ,  [50 , 60 ,  70 , 80]  ,  [90 , 100 , 110 , 120] ]
# print(len(a))#3
# print(a[0])#a[o]
# print(a[1])
# print(a[2])
# print(a[0][2])
# print(a[1][3] )
# print(a[2][1] ) 






 
2# [12/9, 12:08 PM]         : #  Find  outputs  (Home  work)
# a=[ [10 , 20] , [30 , 40 , 50] , [60 , 70 , 80 , 90]]
# # print(How  to  print  1st   inner  list)
# print(a[0])
# # print(How  to  print  2nd   inner  list)
# print(a[1])
# # print(How  to  print  3rd   inner  list)
# print(a[2])
# # print(How  to  print  number  of  elements  in  1st  inner  list)
# print(*a[0])
# print(*a[1])
# print(*a[2])
# # print(How  to  print  number  of  elements  in  2nd  inner  list)
# # print(How  to  print  number  of  elements  in  3rd  inner  list)





#3 [12/9, 12:09 PM]         : #  Find  outputs (Home  work)
# a = [[10 , 20] , [30 , 40] , [50 , 60] , [70 , 80]]
# for  x  in  a:
#     print(x) #[10 , 20] \n [30 , 40] \n [50 , 60] \n [70 , 80]
# print()
# for  x , y  in  a:
# 	print(x , y , sep = '...')#10...20 \n 30...40.








# 4[12/9, 12:09 PM]         : #  Find  outputs (Home  work)
# a = [[10 , 20 , 30] , [40 , 50 , 60] , [70 , 80 , 90]]
# for  x  in  a:
#     print(x)#[10 , 20 , 30] , [40 , 50 , 60] , [70 , 80 , 90]
# print()
# for  x , y ,  z  in   a:
# 	print(x , y , z , sep = '...')#10...20...30 \n 40...50...60




# 5[12/9, 12:09 PM]         : #  Find  outputs (Home  work)
# a = [[10 , 20] , [30 , 40 , 50] , [60 , 70 , 80 , 90]]
# for  x  in  a:
# 	print(x)#[10 , 20] \n [30 , 40 , 50] , [60 , 70 , 80 , 90]
# for  x , y  in  a:
# 	print(x , y ,	sep = '...')#10...20 error




# 6[12/9, 12:09 PM]         : #  Find  outputs  (Home  work)
# a = [[]]
# print(a[0])
# # print(How  to  print  inner  list  in  another  way)
# for x in a:
#     print(x)




# 7[12/9, 12:09 PM]         : #  Find  outputs (Home  work)
# a = [[10 , 20] , [30 , 40 , 50] , [60 , 70 , 80 , 90]]
# for  x , y , *z in  a:
# 	print(x , y ,	z , sep = '...') #10 ...20...[] \n 30 ... 40 ... [50] \n 60 ... 70 ...[ 80 , 90]
# print()	
# for  x , *y , z in  a:
# 	print(x , y ,	z , sep = '...') #10...[]...20 \n 30...[40]...50 \n 60...[70,80]...90
# print()	
# for  *x , y , z in  a:
# 	print(x , y ,	z , sep = '...')#[]...10...20 \n [30]...40...50 \n [60,70]...80...90
# print()	
# for  *x , y , *z in  a: SyntaxError: multiple starred expressions in assignment
# 	print(x , y ,	z , sep = '...')




# 8[12/9, 12:09 PM]         : # Tricky  program
# # #  Find  outputs (Home  work)
# a = [[10 , 20] , [30 , 40 , 50] , [60 , 70 , 80 , 90]]
# print(a)# [[10 , 20] , [30 , 40 , 50] , [60 , 70 , 80 , 90]]
# b = a . copy()
# a[0][1] = 25
# a[1][2] = 55
# a[2][3] = 95
# print(b) #[[10 , 25] , [30 , 40 , 55] , [60 , 70 , 80 , 95]]




# 9[12/9, 12:12 PM]         : #  Find  outputs  (Home  work)
# a = [[10 , 'Rama' , 1000.0] , [20 , 'Sita' , 2000.0] , [15 , 'Rajesh' , 3500.0] , [18 , 'Kiran' , 2800.0] , [5 , 'Amar'  ,5000.0] ]
# print(sorted(a))#5,10,15,18,20  [[5, 'Amar', 5000.0], [10, 'Rama', 1000.0], [15, 'Rajesh', 3500.0], [18, 'Kiran', 2800.0], [20, 'Sita', 2000.0]]
# print(sorted(a , reverse = True))#20,18,15,10,5  [[20, 'Sita', 2000.0], [18, 'Kiran', 2800.0], [15, 'Rajesh', 3500.0], [10, 'Rama', 1000.0], [5, 'Amar', 5000.0]]
# print(a)#[[10 , 'Rama' , 1000.0] , [20 , 'Sita' , 2000.0] , [15 , 'Rajesh' , 3500.0] , [18 , 'Kiran' , 2800.0] , [5 , 'Amar'  ,5000.0] ]





# 10[12/9, 1:19 PM]         : # Find  outputs (Home  work)
# a = [[10 , 20] , [30 , 40 , 50] , [60 , 70 , 80 , 90]]
# b = [ x  for  x  in  a  for  y  in  x]
# print(b)#[[10, 20], [10, 20], [30, 40, 50], [30, 40, 50], [30, 40, 50], [60, 70, 80, 90], [60, 70, 80, 90], [60, 70, 80, 90], [60, 70, 80, 90]]





# 11 [12/9, 1:20 PM]         : #  Nested  comprehension  demo  program (Home  work)
# a = [ [ j  for   j  in   range(i)]   for   i   in   range(5)]
# print(a)#[[], [0], [0, 1], [0, 1, 2], [0, 1, 2, 3]]


# ==================================================================================
# 12 )[12/9, 11:44 AM]         : '''
'''Modify  the  following  program  with  walrus  operator

Hint:  Call  index()  method  only  once
'''
# a = [10 , 20 , 15 , 12 , 14 , 15 , 18 , 19 , 15 , 12 , 25]
# try:
# 	i = -1
# 	while  True:
# 		# print(i)
# 		print(i := a . index(15 , i + 1))
# except:
# 	print(F'15  is  found  {a . count(15)}  times ')
 
 
 
 
 

# # [12/9, 12:08 PM]        : '''
# (Tricky  program)
# Write  a  function  to  determine  mode

# 1) What  is  mode ?  ---> The  element  which  is  repeated  maximum  number  of  times  in  the  list

# 2) Let  input  be  [12 , 20 , 18 , 15 , 10 ,  15 , 10 ,  15 ,  20 , 18 , 15 , 10 , 20 , 15 , 10]
#     What  is  set(list) ?  --->	{12 , 20 , 18 , 15 , 10}
#     How  many  times  is  first  element  12  repeated  in  the  list  ?  ---> 1
#     How  many  times  is  2nd  element  20  repeated  in  the  list  ?  ---> 3
#     How  many  times  is  3rd  element  18  repeated  in  the  list  ?  --->  2
#     How  many  times  is  4th  element  15  repeated  in  the  list  ?  --->  5
#     How  many  times  is  last  element  10  repeated  in  the  list  ?  --->  4
#     What  is  the  mode  ?  --->  15

# 3) mode = 15
#     ctr =  5
# '''



# def  mode(a):
#     s=set(a)
#     c=0
#     for num in s:
#         if a.count(num)>c:
#             mode=num
#             c=a.count(num)
#     return mode,c
# # 	How  to  return  the  mode
# # # End  of  the  function	
# a = eval(input('Enter  List  :   '))
# print('Mode : ' ,  mode(a))




# [12/9, 12:08 PM]         : #  Nested  List  demo  program  (Home  work)
# a = [[10 , 20 , 30 ,  40]  ,  [50 , 60 ,  70 , 80]  ,  [90 , 100 , 110 , 120] ]
# print(a)
# print(len(a))
# # print(How  to  print  1st  inner  list)
# print(a[0])
# # print(How  to  print  2nd  inner  list)
# print(a[1])
# # print(How  to  print  3rd  inner  list)
# print(a[2])
# # print(How  to  print  30)
# print(a[0][2])
# # print(How  to  print  80)
# print(a[1][3])
# # print(How  to  print  100)
# print(a[2][1])







# [12/9, 12:08 PM]         : #  How  to  print  nested  list  in  differnent  ways
# a = [[10 , 20] , [30 , 40 ,  50] , [60 , 70 , 80 , 90]]
# print('Nested list  with  print function')
# print(a)
# print('Each  inner  list   of   outer  list  without  indexes')
# for x in a:
#     print(x)
# # How  to  print  each  inner  list  of  list  'a'  without  using  indexes  (with  for  loop)
# print('Elements  in  the  form   of  matrix   without  using  indexes')
# for x in a:
#     print(*x)
    
# for x in a:
#     for y in x:
#         print(y)
# # How  to   print  elements  of  each  inner  list  without  using  indexes  in  matrix style  (with  nested  loop)
# print('Elements  in  the  form   of  matrix  using  indexes')
# for i in range(len(a)):
#     for j in range(len(a[i])):
#         print(a[i][j],end='\t')
#     print()
# How  to   print  elements  of  each  inner  list  using  indexes  in  matrix style (with  nested  loop)







# [12/9, 12:11 PM]         : '''
# Write  a  function  to  return  transpose  a  matrix
  
# 1) Let  input  be  [[10 , 20 ,  30] , [40 , 50 , 60]]
# 	What  is  the  output  ?  --->  [[10 , 40] , [20 , 50] , [30 , 60]]	
# '''
# def transpose(m):
#     l=[]
#     while m[0]:
#         row=[]
#         for x in m:
            
#             popped=m.pop(0)
#             row.append(popped)
#         l.append(row)
#     return l

# a=eval(input('enter matrix'))
# c=transpose(a)
# print('transpose', c)


# def transpose(m):
#     l = []

#     for i in range(len(m[0])):
#         row = []
#         for j in range(len(m)):
#             row.append(m[j][i])
#         l.append(row)

#     return l


# a = eval(input('Enter matrix: '))
# c = transpose(a)
# print('Transpose:', c)




# [12/9, 12:57 PM]         : # Write  a  program  to  create  a  list  with  cubes  of  2 , 4 , 6 , 8 , 10  with  list  comprehension (Home  work)

# def cubes():
#     a=[x*x*x for x in range(2,11,2)]
#     print(a)

# cubes()

# [12/9, 12:57 PM]         : '''
# (Home  work)
# Write  a  program  to  extract  1st  character  of  each  string  in  capital  letters  in  a  list  of  srings  without  comprehension

# Let  input  be   ['hyd' , 'pune' , 'chennai' , 'vijayawada']
# What  is  the  output ?  ---> ['H' , 'P' , 'C' , 'V']
# '''
# def first_chars(li):
#     r=[]
#     for x in li:
#         r.append(x[0].upper())
#     return r

# a = eval(input('Enter matrix: '))
# c = first_chars(a)
# print('First chars:', c)


# [12/9, 12:57 PM]         : '''
# (Home  work)
# Repeat   previous  program  with  comprehension
# Input :  ['hyd' , 'pune' , 'chennai' , 'vijayawada']
# Output :  ['H' , 'P' , 'C' , 'V']
# '''
# def first_chars(li):
#     print([x[0].upper() for x in li])

# a = eval(input('Enter matrix: '))
# first_chars(a)










# [12/9, 12:59 PM]         : '''
# Write  a  program  to  append  each  word  of  the  sentence  and  its  length  to  a  list
# (word  should  be  in  capital  letters)  without  comprehension

# Let  input  be   hyd  is  green  city
# What  is  the  output ?  --->  [['HYD' , 3] , ['IS' , 2] , ['GREEN' , 5] , ['CITY', 4]]
# '''
# def traverse(sent):
#     l=[]
#     x=sent.upper().split(' ')
    
#     for word in x:
#         res=[]
#         res.append(word)
#         res.append(len(word))
#         l.append(res)
#     return l
    
# a = input('Enter string : ')
# c = traverse(a)
# print('traverse:', c)



# [12/9, 12:59 PM]         : '''
# (Home  work)
# Repeat   previous  program  with  comprehension

# Input :  hyd  is  green  city

# Output :  [['HYD' , 3] , ['IS' , 2] , ['GREEN' , 5] , ['CITY' , 4]]
# '''
# 
# def traverse(sent):
#     l=[[word,len(word)] for word in sent.upper().split(' ')]
#     return l

# a = input('Enter string : ')
# c = traverse(a)
# print('traverse:', c)



# [12/9, 12:59 PM]         : '''
# Write  a  program  to  add  two  lists  of  unequal  length  without  comprehension

# Let  1st  list  be  [10 , 20 , 30 , 40 , 50 , 60 , 70]  and  2nd  list  be  [100 , 200 , 300 , 400]
# What  is   the  result ?  --->  [10 + 100 , 20 + 200 , 30 + 300 , 40 + 400]
# '''
# def add(l1,l2):
#     li=[]
#     for i in range(min(len(l1),len(l2))):
#         li.append(l1[i]+l2[i])
#     return li

# a = eval(input('Enter l1 : '))
# b = eval(input('Enter l2 : '))

# c = add(a,b)
# print('addition:', c)
    
    
    
    
    

# [12/9, 1:00 PM]         : '''
# (Home  work)
# Repeat   previous  program  with  comprehension

# Input1 : [10 , 20 , 30 , 40 , 50 , 60 , 70]
# Input2 :  [100 , 200 , 300 , 400]
# Output :  [110 , 220 , 330 , 440]
# '''
# def add(l1,l2):
#     li=[l1[i]+l2[i] for i in range(min(len(l1),len(l2)))]
#     return li

# a = eval(input('Enter l1 : '))
# b = eval(input('Enter l2 : '))

# c = add(a,b)
# print('addition:', c)




# [12/9, 1:01 PM]         : '''
# Write   a  program  to  initialize  a  nested  list  with  zeroes  without  comprehension

# Let inputs  be  3  and  4
# What  is  the  output ?  --->  [[0 , 0 , 0 , 0] , [0 , 0 , 0 , 0] , [0 , 0 , 0 , 0]]

# Hint:  Use  repetition  operator  *
# '''
# def zeros(n,m):
#     li=[]
#     for i in range(n):
#         res=[]
#         for j in range(m):
#             res.append(0)
#         li.append(res)
#     return li
# x=int(input('enter n: '))
# y=int(input('enter m: '))
# res=zeros(x,y)
# print(res)






# [12/9, 1:02 PM]         : '''
# (Home  work)
# Repeat   previous  program  with  comprehension

# Inputs :  3  and  4

# Output :  [[0 , 0 , 0 , 0] , [0 , 0 , 0 , 0] , [0 , 0 , 0 , 0]]
# '''
# def zeros(n,m):
#     li=[[0 for j in range(m)] for i in range(n) ]
#     return li
# x=int(input('enter n: '))
# y=int(input('enter m: '))
# res=zeros(x,y)
# print(res)







# [12/9, 1:08 PM]         : #  Write   a  program  to  print  even  numbers  between  1  and  20  with  comprehension



#  def print_even(n):
#     l=[print(i) for i in range(2,n,2)]
#     return l
# y=int(input('enter m: '))
# print_even(y)
#

# def print_even(n):
#     for i in range(2,n):
#         if(i%2==0):
#             print(i)
# y=int(input('enter m: '))
# print_even(y)





# [12/9, 1:09 PM]         : '''
# Repeat  previous  program  with  comprehension  and  without  using  if

# Output: [Even  numbers  between  1  and  20]
# '''
#  def print_even(n):
#     for i in range(2,n,2):
#         print(i,end=' ')
# y=int(input('enter m: '))
# print_even(y)















# [12/9, 1:09 PM]         : '''
# Write  a  program  to  print  those  squares  of  1 , 2 , 3 , 4 , ... 20  which  are  divisible   by  2  with  comprehension

# What  is  the  output ?  --->  [4 , 16 , 36 , ... ,  400]
# '''

# def squares(n):
    
#     l=[print(i*i) for i in range(2,n,2)]
#     return l
# y=int(input('enter m: '))
# squares(y)









# [12/9, 1:10 PM]         : #  Repeat  previous  program  with  comprehension  and  without  using  if



# def squares(n):
#     l=[print(i*i) for i in range(2,n) if i%2==0]
#     return l
# y=int(input('enter m: '))
# squares(y)








# [12/9, 1:18 PM]         : '''
# Write  a  program  to  concatenate  each  character  of  1st  string  with  every  character  of   2nd  string  with  comprehension

# Let  1st string  be  HYD  and   2nd string  be   PUNE
# What  is  the  result  ?  --->  ['HP' , 'HU' , 'HN' , 'HE' , 'YP' , 'YU' , 'YN' , 'YE' , 'DP' , 'DU' , 'DN' , 'DE']

# Hint: Same  as  previous  program
# '''

#without comprehension
# def concatenate(s1,s2):
#     li=[]
#     s=''
#     for x in s1:
#         for y in s2:
#             s=(x+y).upper()
#             li.append(s)
#     return li
# x=input('enter string1: ')

# y=input('enter string2: ')
# print(concatenate(x,y))



# def concatenate(s1, s2):
#     li = [(x + y).upper() for x in s1 for y in s2]
#     return li

# x = input('Enter string1: ')
# y = input('Enter string2: ')

# print(concatenate(x, y))






# [12/9, 1:19 PM]         : '''
# Write  a  program  to  convert  a  nested  list  to  list  without  comprehension

# Let  input  be  [ [10 , 20] , [30 , 40 , 50] , [60 , 70 , 80 , 90]]
# What  is  the  output ?  --->  [10 , 20 , 30 , 40 , 50 , 60 , 70 , 80 , 90]
# '''

# def unpack(li):
#     res=[]
#     for x in li:
#         for y in x:
#             res.append(y)
#     return res
    
    
# n=eval(input('enter list'))
# res=unpack(n)
# print(res)
# [12/9, 1:19 PM]         : '''
# Write  a  program  to  convert  a  nested  list  to  list  with  comprehension

# Let  input  be  [ [10 , 20] , [30 , 40 , 50] , [60 , 70 , 80 , 90]]

# What  is  the  output ?  ---> [10 , 20 , 30 , 40 , 50 , 60 , 70 , 80 , 90]
# '''

# def unpack(li):
#     s=[y for x in li for y in x]
#     return s
# n=eval(input('enter list'))
# res=unpack(n)
# print(res)







# [12/9, 1:21 PM]         : '''
# Write  a  program  to  determine  elements  which  are  closer  to  zero

# Array  :     5      -5      0       7     -7     3    -3
#             0        1       2      3      4      5     6
# Which  elements  are  closer  to  zero ?  --->  [-3 , 3]
# '''
def  closer_to_zero(a):	
    s=sorted(a)
    print(s)
    ind=s.index(0)
    return s[ind-1],s[ind+1]
    
# How  to  return  list  of  two  elements  which  are  closer  to  zero
# # End  of  the  function
# How  to  read  a  list  of  +ve  and  -ve  elements
# How  to  call  closer_to_zero()  function
# How  to  print  the  result

a=eval(input('enter list'))
res=closer_to_zero(a)
print(res)
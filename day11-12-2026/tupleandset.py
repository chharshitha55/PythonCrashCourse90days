# [12/11, 11:52 AM] Srinivas Sir: # Find  outputs   (Home  work)
# a = 25 , 10.8 , 3 + 4j , 'Hyd' , True , None , 'Hyd' , 25
# print(a)#( 25 , 10.8 , 3 + 4j , 'Hyd' , True , None , 'Hyd' , 25
# )
# print(type(a))#class tuple 
# a[3] = 'Sec'#error
# a[3 : 6] = 60 , 70 , 80#error
# [12/11, 11:52 AM] Srinivas Sir: # What   are  the  outputs  if  input  is  (10 , 20 , 30 , 40) ?   (Home  work)
# a = input('Enter  Tuple  :  ')
# print(a)# (10 , 20 , 30 , 40)
# print(type(a))#class tuple
# b = eval(a)
# print(b)# (10 , 20 , 30 , 40)
# print(type(b))#class string
# print(len(b))#4
# [12/11, 11:52 AM] Srinivas Sir: # Find  outputs  (Home  work)
# a = (10 , [20 , 30 , 40] , 50 , 60) 
# a[1][0] = 70
# print(a) #(10 , [70 , 30 , 40] , 50 , 60) 
# # a[1] = [80 , 90] 
# print(a)##(10 , [70 , 30 , 40] , 50 , 60) 
# [12/11, 11:52 AM] Srinivas Sir: # Find  outputs  (Home  work)
# a = [10 , (20 , 30 , 40) , 50 , 60]
# a[1][0] = 70
# print(a)
# a[1] = [80 , 90]
# print(a)


# [12/11, 11:52 AM] Srinivas Sir: # Find  outputs   (Home  work)
# a = 25
# b = 10.8
# c = 'Hyd'
# d = True
# x = a , b , c , d
# print(x)#(25,10.8,hyd,true)
# print(type(x))#class tuple


# [12/11, 11:52 AM] Srinivas Sir: # Find  outputs   (Home  work)
# x = 25 , 10.8 , 'Hyd' , True
# a , b , c , d = x  
# print(a) #25
# print(b) #10.8
# print(c) #hyd
# print(d) #true
# # p , q , r =  x #error
# # a , b , c , d  , e = x#error
# [12/11, 11:55 AM] Srinivas Sir: # Find  outputs   (Home  work)
# x = 25 , 10.8 , 'Hyd' , True
# a , *b , c = x
# print(a)#25
# print(b)#[10.8,hyd]
# print(c)#true
# [12/11, 11:55 AM] Srinivas Sir: # Find  outputs   (Home  work)
# tpl = 25 , 10.8 , 'Hyd' , True
# a , b , *c , d , e = tpl
# print(a)#25
# print(b)#10.8
# print(c)#[]
# print(d)#hyd
# print(e)#true
# [12/11, 11:55 AM] Srinivas Sir: # Find  outputs   (Home  work)
# x = 25 , 10.8 , 'Hyd' , True , 3 + 4j
# a , b , _ , d , _= x
# print(a)#25
# print(b)#10.8
# print(_)#3+4j
# print(d)#True
# print(_)#3+4j
# [12/11, 11:58 AM] Srinivas Sir: # tuple()  function  demo  program   (Home  work)
# a = range(100 , 150 , 10)
# b = tuple(a)
# print(b)#(100,110,120,130,140)
# print(type(b))#class tuple
# c = [10 , 20 , 15, 18]
# d = tuple(c)
# print(d)#(10,20,15,18)
# e = tuple('Vamsi')
# print(e)#('v','a','m','s','i')
# # print(tuple(25))#error
# print(tuple())#()


# '''
# tuple()  function
# --------------------
# 1) What  does  tuple(sequence)  do  ?  ---> Converts  sequence  to  tuple

# 2) What  does  tuple(No-args)  do  ?  ---> Returns  an  empty  tuple

# 3) Is  tuple(non-sequence)  valid ?  ---> No  becoz  tuple()  function  expects  sequence  but  non-sequence  is  passed

# 4) How  many  arguments  can  tuple()  function  have ?  ---> 1 (or)  none  but  not  more  than  one
# '''



# [12/11, 12:01 PM] Srinivas Sir: # index()  and  count()  methods  demo  program   (Home  work)
# a = (10 , 20 , 15 , 12 , 14 , 15 , 18 , 19 , 15 , 12 , 25)
# b=[]
# for i in range(len(a)):
#     if a[i]==15:
#         b.append(i)
# c=a.count(15)
# print(b)
# print(c)
# #     0    1      2     3    4     5     6    7     8    9    10
# How  to  print  index  of  each  15  in  tuple  'a'  and  also  print  number  of  times  15  is  in  the  tuple
# [12/11, 12:49 PM] Srinivas Sir: #  How  to  modify  an  element  of  tuple ?    (Home  work)
# a  =  10 ,  20 ,  30 ,   40 ,  50
# #     0      1       2       3      4
# # a[2] = 35#error
# print(a)#10 20 35 40 50
# print(id(a))#adress of a
# # How  to  modify  30  in  tuple  to  35
# b=list(a)
# # b.insert()#expected 2 args got 0
# print(a)
# print(id(a))
# [12/11, 12:49 PM] Srinivas Sir: # How  to  delete  an  element  of  tuple ?   (Home  work)
# a  = 10 , 20 , 30 , 40 , 50
# #    0     1    2   3    4
# # a . remove(30)#error
# # del  a[2]#error
# # a . pop(2)#error
# print(a)#( 10 , 20 , 30 , 40 , 50)
# print(id(a))#add1
# # How  to  remove  30  from  tuple  'a'
# a=a[:2]+a[3:]
# print(a)#( 10 , 20 , 40 , 50)
# print(id(a))#add2


# [12/11, 12:50 PM] Srinivas Sir: # Tuple  Comprehension
# g = (x * x   for   x   in   range(5)) 
# print(type(g)) #empty generator is created so <class 'generator'>
# print(g)  #type and address of generator
# print(*g) #0 1 4 9 16
# t = tuple(x * x   for   x   in   range(5)) 
# print(t) #(0,1,4,9,16)
# print(type(t))#class tuple



# [12/11, 12:50 PM] Srinivas Sir: #  Nested   tuple  (Home  work)
# a = ( (10 , 20)  ,  (30 , 40 , 50)  ,  (60 , 70 , 80 , 90) )
# print(a)#( (10 , 20)  ,  (30 , 40 , 50)  ,  (60 , 70 , 80 , 90) )
# print(type(a))#class tuple
# print(len(a))#3
# # print(How  to  print  1st  inner  tuple)
# print(a[0])
# # print(How  to  print  2nd  inner  tuple)
# print(a[1])
# # print(How  to  print  3rd  inner  tuple)
# print(a[2])
# # print(How  to  print  20)
# print(a[0][1])
# # print(How  to  print  50)
# print(a[1][2])
# # print(How  to  print  90)
# print(a[2][3])




# [12/11, 12:50 PM] Srinivas Sir: # Find  outputs  (Home  work)
# a = ((10 , 20 , 30),)
# # print(How  to   print  inner  tuple)
# print(a[0])
# # print(How  to   print  inner  tuple  in  another  way)
# print(*a)
# # print(How   to  print   10)
# print(a[0][0])
# # print(How   to  print   20)
# print(a[0][1])
# # print(How   to  print   30)
# print(a[0][2])
# b = ((),)
# # print(How  to   print  inner  tuple  of  tuple  'b')
# print(b[0])
# # print(How  to   print  inner  tuple  of  tuple  'b'  in  another  way)
# print(*b)


# [12/11, 12:50 PM] Srinivas Sir: #  Find  outputs (Home  work)
# a = ((10 , 20 , 30))
# print(a)#(10,20,30)
# print(*a)#10 20 30
# b = (())
# print(b)#()
# print(*b)#nothing will be printed


# =====================================================================================================================


# [12/11, 12:51 PM] Srinivas Sir: # What  are  the  outputs  if  input  is  {10 , 20 , 15 , 18 , 20 , 12 , 18}
# a = input('Enter  Set  :  ')
# print(a)#'{10 , 20 , 15 , 18 , 20 , 12 , 18}'
# print(type(a))#class str
# b = eval(a)
# print(b)#{10,20,15,18,12}
# print(type(b))#class set


# [12/11, 12:53 PM] Srinivas Sir: # Find  outputs  (Home  work)
# print({[10 , 20 , 30]}) #error
# print({{10 , 20 , 30}}) #error
# print({{}}) #error cannot use 'dict' as a set element
# print({(10 , 20 , 30)}) #{(10 , 20 , 30)}
# print({(10 , 20 , [30 , 40] , 50 , 60)})#error


# [12/11, 12:53 PM] Srinivas Sir: # How  to  print  set  in  differnet ways  (Home  work)
# a = {25 , True , 'Hyd' , 10.8}
# print('set  with  print  function')

# print(a)#{25 , True , 'Hyd' , 10.8}
# print('Iterate  elements  of  set  with  for  loop')
# for x in a:
#     print(x)
# How  to  iterate  set  with  for  loop



# [12/11, 12:53 PM] Srinivas Sir: # Find  outputs  (Home  work)
# a = 'Hyd'
# b = True
# c = 25
# d = 1
# e = 'Hyd'
# s = {a , b , c , d , e} 
# print(s)#{hyd, true, 25}
# print(len(s)) #3
# print(type(s))#class set


# [12/11, 12:53 PM] Srinivas Sir: # Find  outputs  (Home  work)
# s = {'Hyd',  25,  True,  10.8 }
# print(s)#{'Hyd',  25,  True,  10.8 }
# a , b , c , d = s
# print(a)#hyd
# print(b)#25
# print(c)#True
# print(d)#10.8



# [12/11, 12:53 PM] Srinivas Sir: # Find  outputs  (Home  work)
# s = {'Hyd',  25,  True,  10.8 }
# print(s) #{'Hyd',  25,  True,  10.8 }
# a , *b = s
# print(a)#hyd
# print(b)#[25,true,10.8]
# print(type(b))#class list

# [12/11, 12:53 PM] Srinivas Sir: # Find  outputs  (Home  work)
# s = {'Hyd',  25,  True,  10.8 }
# print(s)#{'Hyd',  25,  True,  10.8 }
# a , *b , c = s
# print(a)#hyd
# print(b)#[25,true]
# print(c)#10.8


# [12/11, 12:53 PM] Srinivas Sir: # Find  outputs  (Home  work)
# s = {20 , 10 , 20 , 10}
# print(s)#{20 , 10 }
# x , y = s
# print(x)#10
# print(y)#20
# [12/11, 12:56 PM] Srinivas Sir: # set()  function  demo  program  (Home  work)
# a = range(100 , 151 , 10)
# b = set(a)
# print(b)#{100,110,120,130,140,150}
# c = [10 , 20 , 15 , 18 , 10 , 50 , 20 , 12 , 18]
# d = set(c)
# print(d)#{10,20,15,18,50,12}
# e = set('Rama  rAo')
# print(e)#{R,a,m, ,o,r,A}
# # print(set(25))#'int' object is not iterable
# print(set())#set()


# '''
# set()  function
# -----------------
# 1) What  does  set(sequence)  do ?  ---> Converts  sequence  to  set

# 2) What  does  set(No-args)  do ?  ---> Returns  an  empty  set

# 3) How  many  arguments  can  set()  function  have ?  ---> Zero  (or) One  but  not  more  than  one

# 4) Is  set(non-sequence)  valid ?  ---> No  becoz  set()  function  expects  sequence  but  non-sequnce  is  passed
# '''



 
# [12/11, 1:00 PM] Srinivas Sir: # add()  method  demo  program  (Home  work)
# a = set()
# a . add(True)
# a . add(25)
# a . add(10.8)
# a . add(1)
# a . add('Hyd')
# a . add(25)
# a . add(None)
# a . add('Hyd')
# a . add(1.0)
# print(a)#(True,25,10.8,'hyd',none)
# # a . add(10 , 20 , 30)
# # a . add([10,20,30])


# '''
# add()   method
# -----------------
# 1) What  does  add(x)  do ?  --->  Inserts   'x'  any  where  in  the  set  becoz  set  is  unordered

# 2) How  many  arguments  can  add()  method  have ?  --->  Single

# 3) Is  set . add(mutable-object)  valid ? --->  No  becoz  set  can  not  have  mutable  element

# 4) In  other  words,  argument  of  add()  method  should  be  immutable  object  only

# 5) What  does  set . add(sequence)  do  ?  --->  Inserts  sequence  any  where  in  the  set  but  not  elements  of  sequence
# 												                          (Like  append()  method  of  list  class)
# '''
# [12/11, 1:00 PM] Srinivas Sir: # Find  outputs  (Home  work)
# a = {25 , 10.8 , 'Hyd' , True}
# tpl = (10 , 20 , 30)
# print(a)#{25 , 10.8 , 'Hyd' , True}
# print(id(a))#add1
# a . add(tpl)
# a . add('Sec')
# print(a)#{25 , 10.8 , 'Hyd' , True,(10 , 20 , 30),sec}
# print(id(a))#add1
# print(len(a))#6
# a . add([100 , 200 , 300])#error
# a . add(set())#error
# a . add({ })#error


# [12/11, 1:02 PM] Srinivas Sir: # Find  outputs (Home  work)
# s = set()
# tpl = (10 , 20 , 15 , 18)
# s . add(tpl)
# print(s)#{(10 , 20 , 15 , 18)}
# print(len(s))#1



# [12/11, 1:02 PM] Srinivas Sir: # update()  method  demo program  (Home  work)
# tpl = (10 , 20 , 15, 18 , 10 , 20)
# s = set()
# s . update(tpl)
# print(len(s))#4
# print(s)#{10 , 20 , 15, 18}
# # s . update(25)


# '''
# update()  method
# --------------------
# 1) What  does  update(sequence)  do ?  --->  Inserts  elements  of  sequence  anywhere  in  the  set  but  not  sequence
# 											                         (Like  extend()  method  of  list  class)

# 2) Is  update(non-sequnece)  valid ?   ---> No  becoz  update()  method  expects  sequence  only

# 3) How  many  arguments  can  update()  method  have ?  ---> One  (or)  more
# '''




# [12/11, 1:02 PM] Srinivas Sir: # Find  outputs  (Home  work)
# a = [10 , 20 , 30]
# b = {30 , 40,50 }
# c = (50 , 60 , 70)
# s = set()
# s . update(a , b , c)
# print(s)#{10,20,30,40,50,60,70}
# print(len(s))#7
# # s . add(a , b , c)#error



# [12/11, 1:02 PM] Srinivas Sir: # Find  outputs  (Home  work)
# a = set()
# a . update('Rama Rao')
# print(a)#{R a m  o}
# print(len(a))#5
# # a . update(3 + 4j , 10.8 , True)



# [12/11, 1:03 PM] Srinivas Sir: # copy()  method  demo  program  (Home  work)
# a = {10 , 20 , 15 , 18}
# print(a)# {10 , 20 , 15 , 18}
# b = a . copy()
# print(b)# {10 , 20 , 15 , 18}
# print(a  is  b)#false
# print(a  ==  b)#true
# c = a
# print(a  is  c)#true


# '''
# What  does  copy()  method  do ?  ---> Returns  a  new  set  with  same  element
# '''


# [12/11, 1:07 PM] Srinivas Sir: # pop()  method  demo  program  (Home  work)
# a = {25 , 10.8 , 'Hyd' , True}
# print(a)  #{25 , 10.8 , 'Hyd' , True}
# print(a . pop())  #25
# print(a . pop())  #10.8
# print(a . pop())  #hyd
# print(a . pop())  #true
# # print(a . pop()) #error
# print(a) #set()
# b = {10 , 20 , 30 , 40}
## print(b . pop(2))  #error as set is not not indexed


# '''
# pop()  method
# ----------------
# 1) What  does  pop(No-args)  method  do ?  --->  Removes  first  element  of  the  set  and  returns  the  deleted  element

# 2) What  does  emptyset . pop()  do ?  ---> Raises  error

# 3) Is  set . pop(index)  valid ?  --->  No  becoz  set  is  not  indexed

# 4) How  many  arguments  can  pop()  method  have  ?  --->  Zero
# '''
# [12/11, 1:07 PM] Srinivas Sir: # remove()  method  demo  program  (Home  work)
# a = {25 , 10.8 , 'Hyd' , True}
# print(a)  
# a . remove('Hyd')
# print(a)  
# a . remove('Sec')   


# '''
# remove()   method
# ----------------------
# 1) What  does  remove(x)  do ?  --->  Removes  'x'  from  the   set

# 2) What  does  remove(Invalid-element)  do ?  ---> Raises  error

# 3) What  is  the  argument  of  remove()  method ?  --->  Element  to  be  removed
# '''






# [12/11, 1:08 PM] Srinivas Sir: # discard()  method  demo  program (Home  work)
# a = {25 , 10.8 , 'Hyd' , True}
# print(a)#{25 , 10.8 , 'Hyd' , True}
# a . discard('Hyd')
# print(a)#{25,10.8,true}
# a . discard('Sec')
# print(a)#{25,10.8,true}
# # a . remove('Sec')#error




# '''
# discard()  method
# ---------------------
# 1) What  does  discard(x)  do ?  ---> Removes  'x'  from  the  set

# 2) What  does  discard(Invalid-element)  do ?  ---> Nothing

# 3) In  other  words,  discard(invalid-element)  does  not  raise  error  nor  performs  deletion
# '''



# [12/11, 1:13 PM] Srinivas Sir: # clear()  method  demo  program (Home  work)
# a = {10 , 20 , 15 , 18}
# print(a)#{10 , 20 , 15 , 18}
# a . clear()
# print(a)#set()
# print(len(a))#0


# '''
# What  does  clear()  method  do ?  --->  Removes  all  the  elements  of  set  and  set  becomes  empty
# '''
# [12/11, 1:13 PM] Srinivas Sir: # union()  method  demo  program
# a = {10 , 20 , 30 , 40}
# b = {30 , 40 , 50 , 60}
# c = a . union(b)
# print(c)#{10,20,30,40,50,60}
# print(type(c))#class set
# d = a | b
# print(d)#{10,20,30,40,50,60}
# print(type(d))#class set
# print(c  is  d)#false
# print(c  ==  d)#true
# # print(a + b)#error


# '''
# union()  method
# ------------------
# 1) What  does  a . union(b)  do ?  ---> Concatenates  sets  'a'  and  'b'  to  form  a  new  set   and  returns  the  new  set

# 2) a . union(b)
#     Is  set  'a'   modified ?  --->  No  becoz  results  are  stored  in  a  new  set

# 3) Is  set . union(list)  valid  ?  ---> Yes  becoz  argument  of  union()  method  can  be  any  sequence  but  not  necessarily  set

# 4) What  is  another  way  to  concatenate  two  sets ?  ---> a | b

# 5) Is  set + set  valid ?  --->  No  becoz  sets  can  not  be  concatenated  with  +  operator

# 6) Is  set | list  valid ?  --->  No  becoz  operands  of  |  operator  should  be  either  sets  (or)  dictionaries

# 7) Is  list . union(set)  valid ?  ---> No  becoz  list  class  does  not  have  union()  method  
# '''




# [12/11, 1:13 PM] Srinivas Sir: # Find  outputs  (Home work)
# # a = {10 , 20 , 30 , 40}
# # b = [30 , 40 , 50 , 60]
# # print(a . union(b))#{10,20,30,40,50,60}
# print(a | b)#error
# print(b . union(a))#error
# print(a + b)#error





# [12/11, 1:16 PM] Srinivas Sir: # intersection()   method  demo  program (Home  work)
# a = {10 , 20 , 30 , 40}
# b = {30 , 40 , 50 , 60}
# c = a . intersection(b)
# print(c)#{30,40}
# print(type(c))#class set
# d = a & b
# print(d)#{30,40}
# print(type(d))#class set
# print(c  is  d)#false
# print(c  ==  d)#true


# '''
# intersection()  method
# ---------------------------
# 1) What  does  a . intersection(b)  do ?  --->  Returns  a  set  with  common  elements  of  sets   'a'  and  'b'

# 2) Is  set . intersection(list)  valid  ?  ---> 											
# 										Yes  becoz  argument  of  intersection()  method  can  be  any  sequence  but  not  necessarily  set

# 3) What  is  another  way  to  obtain  common  elements ?  ---> a & b

# 4) Is  set & list  valid ?  ---> No  becoz  operands  of  &  operator  should  be  sets  only

# 5) Is  list . intersection(set)  valid ?  --->  No  becoz  list  class  does  not  have  intersection()  method  
# '''
# [12/11, 1:17 PM] Srinivas Sir: # difference()   method  demo  program  (Home  work)
# a = {10 , 20 , 30 , 40}
# b = {30 , 40 , 50 , 60}
# c = a . difference(b)#{10,20}
# print(c)
# print(type(c))#class set
# d = a - b
# print(d)#{10,20}
# print(type(d))#class set
# print(c  is  d)#false
# print(c  ==  d)#true


# '''
# difference()  method
# ------------------------
# 1) What  does  a . difference(b)  do ? --->  Returns  a  set  with  those  elements  of  set  'a'  which  are  not  in  'b'

# 2) Is  set . difference(list)  valid  ?  ---> 											
# 										Yes  becoz  argument  of  difference()  method  can  be  any  sequence  but  not  necessarily  set

# 3) What  is  the  alternative  to  a . difference(b) ?  ---> a - b

# 4) Is  set - list  valid ?  ---> No  becoz  operands  of  -  operator  should  be  sets  only
# '''



# [12/11, 1:19 PM] Srinivas Sir: # symmetric_difference()   method  demo  program  (Home  work)
# a = {10 , 20 , 30 , 40}
# b = {30 , 40 , 50 , 60}
# c = a . symmetric_difference(b)
# print(c)#{10,20,50,60}
# print(type(c))#class set
# d = a ^ b
# print(d)#{10,20,50,60}
# print(type(d))#class set
# print(c   is   d)#false
# print(c  ==   d)#true





# '''
# symmetric_difference()  method
# ---------------------------------------
# 1) What  does  a . symmetric_difference(b)  do ? ---> Returns  a  set  with  all  the  elements  of  sets   'a'  and  'b'  
# 						                                                             without  common  elements
# 																					 i.e.  Union  -  Intersection

# 2) Is  set . symmetric_difference(list)  valid  ?  ---> Yes  becoz  argument  can  be  any  sequence  but  not  necessarily  set

# 3) What  is  the  alternative  to  a . symmetric_difference(b) ?  ---> a ^ b

# 4) Is  set ^ list  valid ?  ---> No  becoz  operands  of  ^  operator  should  be  sets  only
# '''






# [12/11, 1:19 PM] Srinivas Sir: # Find  outputs  (Home  work)
# a = {x * x  for   x   in   range(10)}
# print(a)#{0 1 4 9 16 25 36 49 64 81}
# print(type(a))#class set






# ================================================================================================================
# [12/11, 1:23 PM] Srinivas Sir: '''
# (Home  work)
# Write  a  program  to  remove  duplicate  characters  of  the  string  using  set

# def removedups(str):
#     a=set(str)
#     s=''
#     return s.join(a)
# i=input('enter string:')
# print('res:',removedups(i))
# 1) Let  input  be   Rama  Rao
#     What  is  the  output  ? ---> Ram<space>o

# 2) Both  input  and  output  are  strings

# 3) How  to  convert  string  to  set  ?  ---> set(string)
#     How  to  convert  set  to  string ?  ---> '' . join(set)

# 4) What  is  the  result  of  str({'H' , 'y' , 'd'})  ? ---> "{'H' , 'y' , 'd'}"  but  not  'Hyd'
# '''
# =====================================================================================================================
# [12/11, 1:24 PM] Srinivas Sir: '''
# Write  a  program  to  remove  duplicate  elements  of   list  using  set

# 1) Let  input  be  [False , 25 , 10.8 , 1  , 25 , 0 , 'Hyd' ,  10.8 , 1.0 , None , 'Sec' , 'Hyd' , True  ]
#     What  is  the  output ?  ---> [False , 25 , 10.8 , 1 , 'Hyd' , None , 'Sec']

# 2) Both  input  and  output  are  lists
# '''
# def remove_duplicates(a):
#     s=set(a)
#     res=list(s)
#     return res
# i=eval(input('enter list:'))
# print('res:',remove_duplicates(i))

#     How  to  remove  duplicate  elements  of  list  using  set
# # End  of  the  function	
# How  to  read  list
# How  to  call  remove_duplicates()  function
# How  to  print  the  result
# =====================================================================================================================
# [12/11, 1:25 PM] Srinivas Sir: '''
# Write  a  program  to   obtain  common  elements  between  two  lists  using  sets

# 1) Let  1st  list  be  [10 , 20 , 30 , 40 , 50 , 60]  and  2nd  list  be  [30 , 40 , 70 , 80 , 20]
#     What  is  the  output ?  ---> [20 , 30 , 40]

# 2) Both  input  and  output  are  lists
# '''


# def common_elements(a , b):
#     l=set(a)
#     res=l.intersection(b)
#     return list(res)
# i=eval(input('enter list1:'))
# j=eval(input('enter list2:'))
# print('res:',common_elements(i,j))


# 	How  to  return  list  with  common  elements  of  lists  'a'  and  'b'
# # End  of  the  function
# How  to  read  1st  list
# How  to  read  2nd  list
# How  to  call  common_elements()  function
# How  to  print  the  result
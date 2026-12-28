# [12/17, 2:38 PM] Srinivas Sir: '''
# Write  a  program  to  print  distinct  vowels  of  the  string  by  using  set

# 1) Let  input  be  RamA  Rao
#     What  is  the  output  ?  --->  AO  (case  is  ignored)

# 2) Both  input  and  output  are  strings
# '''



# def  vowels(str):
#     u=str.upper()
#     s=set(u)#{'R','A','M',' ','O'}
#     vow='AEIOU'
#     k=''
#     for ch in s:
#         if ch in vow:
#                 k+=ch
#     return k
# s=input('enter string: ')
# print('result: ', vowels(s))




# 	How  to  return  distinct  vowels  of  the  string  by  using  set
# # End  of  the  function	
# How  to  read  a  string
# How  to  call  vowels()  function
# How  to  print  the  result







# [12/17, 2:51 PM] Srinivas Sir: #  How  to  access  values  of  dictionary (Home  work)
# a  =  {'Empno'  :  25 ,  'Ename'  :  'Rama  Rao'  ,  'Sal'  :  1000.65  }
# print(a['Empno'])#How  to  print  value  25  in  dict  'a'
# print(a['Ename'])#How  to  print  'Rama Rao'  in  dict  'a'
# print(a['Sal'])#How  to  print  value  1000.65   in  dict  'a'



# [12/17, 2:52 PM] Srinivas Sir: # How  to  modify  values  of  dictionary  (Home  work)
# a  =  {'Empno'  :  25,  'Ename'  :  'Rama  Rao'  ,  'Sal'  :  1000.65  }
# print(a)#{'Empno'  :  25,  'Ename'  :  'Rama  Rao'  ,  'Sal'  :  1000.65  }
# print(id(a))#add1
# # How  to  modify  1000.65  to  2000
# a['Sal']=2000
# a['Ename']='Sita'
# a['Empno']=35
# # How  to  modify  'Rama  Rao'  to  'Sita'
# # How  to  modify  25   to  35
# print(a)#{'Empno': 35, 'Ename': 'Sita', 'Sal': 2000}
# print(id(a))#add1



# [12/17, 2:52 PM] Srinivas Sir: #  How  to  append  key : value  pairs  to dictionary  (Home  work)
# a  =  {'Empno'  :  25,  'Ename'  :  'Rama  Rao'  ,  'Sal'  :  1000.65  }
# print(a)#{'Empno'  :  25,  'Ename'  :  'Rama  Rao'  ,  'Sal'  :  1000.65  }
# # How  to  append  'Gender' : 'M'  to  dictionary  'a'
# # How  to  append  'Married' :  True  to  dictionary  'a'
# a['Gender']='M'
# a['Married']=True
# print(a)#{'Empno': 25, 'Ename': 'Rama  Rao', 'Sal': 1000.65, 'Gender': 'M', 'Married': True}



# [12/17, 2:52 PM] Srinivas Sir: # Find  outputs (Home  work)
# a = {}
# # How  to  append  10 : 'Rama'  to  dictionary  'a'
# a[10]='Rama'
# # How  to  append  20 : 'Sita'  to  dictionary  'a'
# a[20]='Sita'
# a[15]='Rajesh'
# a[18]='Kiran'
# # How  to  append  15 : 'Rajesh'  to  dictionary  'a'
# # How  to  append  18 : 'Kiran'  to  dictionary  'a'
# print(a)#{10: 'Rama', 20: 'Sita', 15: 'Rajesh', 18: 'Kiran'}



# # [12/17, 2:52 PM] Srinivas Sir: # How  to  remove  key : value  pairs  of  dictionary  (Home  work)
# a =  {'Empno'  :  25,  'Ename'  :  'Rama  Rao'  ,  'Sal'  :  1000.65  }
# print(a)#{'Empno'  :  25,  'Ename'  :  'Rama  Rao'  ,  'Sal'  :  1000.65  }
# # How  to  remove  'Sal' : 1000.65  from  dictionary  'a'
# a.pop('Sal')
# # del a['Sal']
# print(a)#{'Empno': 25, 'Ename': 'Rama  Rao'}




# [12/17, 2:52 PM] Srinivas Sir: #  in  and  not  in  operators  (Home  work)
# a =  {10 : 20 , 30 : 40 , 50 : 60 , 70 : 80}
# print(30  in  a . keys())#True
# print(60  in  a . keys())#False
# print(60  in  a . values())#t
# print(30  in  a . values())#false
# print(50  in  a)#true
# print(20  in  a)#false
# print(70  not  in  a . keys())#false
# print(40  not  in  a . values())#false
# print(25  not  in  a)#true




# [12/17, 2:52 PM] Srinivas Sir: # What  are  the  outputs  if  input  is  {10: 'A', 20: 'B', 15: 'C' , 20 : 'D'}
# a = input('Enter  dictionary  :  ')
# print(a)#{}
# print(type(a))#class string
# b = eval(a)
# print(b)#{}
# print(type(b))#class dict



# [12/17, 2:52 PM] Srinivas Sir: #  *   and  **  operators  demo  program
# a = {10 : 'Rama' , 20 : 'Sita' , 15 : 'Rajesh' , 18 : 'Kiran'}
# b = {*a}
# print(b)#{10,20,15,18}
# print(type(b))#class set
# c = {**a}
# print(c)# {10 : 'Rama' , 20 : 'Sita' , 15 : 'Rajesh' , 18 : 'Kiran'}
# print(type(c))#class dict
# print(a   is   c)#false
# print(a  ==   c)#true




# [12/17, 2:53 PM] Srinivas Sir: #  Find  outputs  (Home  work)
# a = {10 : 'Rama' , 20 : 'Sita' , 15 : 'Rajesh' , 18 : 'Kiran'}
# b = {**a}
# print(b)#{10 : 'Rama' , 20 : 'Sita' , 15 : 'Rajesh' , 18 : 'Kiran'}
# print(a  is  b)#false
# print(a  ==  b)#true
# c = a#
# print(a  is   c)#true
# print(a  ==  c)#true



# [12/17, 2:53 PM] Srinivas Sir: # Find  outputs  (Home  work)
# a = {10 : 'Rama' , 20 : 'Sita' , 15 : 'Rajesh'}
# b = {18 : 'Kiran' , 14 : 'Amar' , 20  : 'Manohar'}
# c = {25 : 'Ramesh' , 19 : 'Krishna' , 15 : 'Radha' , 14 : 'Srinivas'}
# d = {*a , *b , *c}
# print(d)#{10, 14, 15, 18, 19, 20, 25}
# print(type(d))#class set
# e = {**a , **b , **c}
# print(e)#{10: 'Rama', 20: 'Manohar', 15: 'Radha', 18: 'Kiran', 14: 'Srinivas', 25: 'Ramesh', 19: 'Krishna'}
# print(type(e))#class dict



# [12/17, 2:56 PM] Srinivas Sir: #  Find  outputs  (Home  work)
# a = {10 : 20 , 30 : 40}
# b = {30 : 50 , 10 : 60}
# # print(a + b)#error
# c = {**a , **b}
# print(c)#{10:60,30:50}
# d = a | b
# print(d)#{10:60,30:50}



# [12/17, 2:57 PM] Srinivas Sir: '''
# (Home  work)
# Write  a  program  to  create  a  dictionary  with  emp  names  and  salaries

# Hint:  Append  each  emp  name  and  salary  to  dictionary  'a'
# '''


# def  create_dict(n):
#     d={}
#     for i in range(n):
#         emp=input('enter emp name: ')
#         sal=input('enter salary:')
#         d[emp]=sal
#     return d
# i=int(input('enter no:'))
# print('dictionary: ', create_dict(i))


# 	How  to  return  dict  with  user  inputs
# # End  of  the  function
# How  to  read  number  of  employees
# How  to  call  create_dict()  function
# How  to  print  the  result






# [12/17, 3:01 PM] Srinivas Sir: ''' (Home  work)
# Write  a  program  to  convert  a  string  to  dictionary

# Input :  "Emp no = 25 , Emp name = Rama  Rao , sal = 10000.0 , gender = m"

# What  is  the  output ?  --->  {Emp no : 25 , Emp name  :  Rama Rao , sal : 10000.0 , gender : m}

# Hint :  Use  split()  method  twice
# '''
# def  str_to_dict(a):
#     f=a.split(',')
#     d={}
#     for c in f:
#         x,y=c.split('=')
#         d[x]=y
#     return d
# 	How  to  convert  string  to  dictionary  and  return  dictionary
# # End  of  the  function	
# How  to  read  string
# str=input('enter string')
# print('result ',str_to_dict(str))
# How  to  call  str_to_dict()  function
# How  to  print  the  result






# [12/17, 3:06 PM] Srinivas Sir: # len()  function  demo  program  (Home  work)
# a  =  {'Empno'  :  25,  'Ename'  :  'Rama  Rao'  ,  'Sal'  :  1000.65  }
# print(len(a))#3
# b = {}
# print(len(b))#0


# '''
# What  does  len(dict)  do ?  --->  Returns  number  of  key : value  pairs  in  the  dictionary
# '''




# [12/17, 3:06 PM] Srinivas Sir: # sum()  function demo  program  (Home  work)
# a = {10 : 20 , 30 : 40 , 50 : 60}
# print(sum(a . keys()))#90
# print(sum(a . values()))#120
# print(sum(a))#90
# # print(sum(a . items()))#error





# [12/17, 3:06 PM] Srinivas Sir: # max()  and  min()   functions  demo  program  (Home  work)
# a = {10 : 20 , 30 : 25 , 40 : 5 , 7 : 28 , 9 : 50}
# print(max(a . keys()))#40
# print(min(a . keys()))#7
# print(max(a . values()))#50
# print(min(a . values()))#5
# print(max(a . items()))#(40,5)
# print(min(a . items()))#(7,28)
# print(max(a))#40
# print(min(a))#7



# [12/17, 3:09 PM] Srinivas Sir: # dict()  function  demo program (Home  work))
# a = [ (10 , 'Hyd') , (20 , 'Sec') , (15 , 'Cyb') , (20 , 'Pune')]
# b = dict(a)#{10: 'Hyd', 20: 'Pune', 15: 'Cyb'}
# print(b)#{(10 , 'Hyd') , (20 , 'Sec') , (15 , 'Cyb') , (20 , 'Pune')}
# c = ( ['R' , 'Red'] , ['G' , 'Green'] , ['B' , 'Blue'] , ['G' , 'Gray'])
# d = dict(c)
# print(d)#{'R': 'Red', 'G': 'Gray', 'B': 'Blue'}
# e = [[10 , 20 , 30] , [40 , 50 , 60] , [70 , 80 , 90]]
# # print(dict(e))#error
# f = [[10] , [20] , [30]]
# # print(dict(f))#error
# # print(dict([10 , 20]))#error
# g = [[10 , [20 , 30]] , [40 , [50 , 60]] , [70 , [80 , 90]]]
# print(dict(g))#{10:[20,30],40:[50,60],70:[80,90]}
# # h = [[[10 , 20] , 30] , [[40 , 50] , 60] , [[70 , 80] , 90]]
# # print(dict(h))#cannot use 'list' as a dict key
# i = [[(10 , 20) , 30] , [(40 , 50) , 60] , [(70 , 80) , 90]]
# print(dict(i))#{(10,20):30,(40,50):60,(70,80):90}
# j = dict(x = 10 , y = 20 , z = 15) 
# print(j)#{x:10,y:20,z:15}


# '''
# dict()  function
# ------------------
# 1) What  is  the  argument  of  dict()  function ?  --->											
# 											Nested  sequence  such  as  list  of  tuples , list  of  lists , tuple  of  tuples , tuple  of  lists,
# 											set  of  tuples  and  so  on

# 2) What  does  dict(nested-sequence)  do ?  --->  Converts  nested  sequence  to  dictionary

# 3) How  many  elements  can  each  inner  sequence  have ?  --->  Exactly  two  elements
#     What  are  the  two  elements  of   each  inner  sequence ?  ---> key  and   value

# 4) Is  dict(sequence)  valid ?  --->  No  becoz  argument  should  be  a  nested  sequence
# '''



# [12/17, 3:09 PM] Srinivas Sir: # sorted()  function  (Home  work)
# a = {10 : 'Red' , 20 : 'Green' , 15 : 'Blue' , 18 : 'Yellow' , 5 : 'White'}
# b = sorted(a . keys())
# print(b)#[5, 10, 15, 18, 20]
# c = sorted(a . values())
# print(c)#['Blue', 'Green', 'Red', 'White', 'Yellow']
# d = sorted(a . items())
# print(d)#[(5, 'White'), (10, 'Red'), (15, 'Blue'), (18, 'Yellow'), (20, 'Green')]
# f  = sorted(a  , reverse = True)
# print(f)#[20, 18, 15, 10, 5]
# print(a)#{10: 'Red', 20: 'Green', 15: 'Blue', 18: 'Yellow', 5: 'White'}




# [12/17, 3:10 PM] Srinivas Sir: '''
# Write  a  program  to  sort  dictionary  wrt  keys  (Home  work)

# 1) Let  input  be   {10 : 'A' , 20 : 'B' , 15 : 'C' , 5 : 'D' , 12 : 'E'}
#     What  is  the  output ?  ---> {5 : 'D' , 10 : 'A' ,  12 : 'E' ,  15 : 'C' , 20 : 'B'}

# 2) Both  input  and  output  are  dictionaries

# 3) Hint:  Use  sorted()  function
# '''
# def  sort(a):
#     b=a.items()
#     return dict(sorted(b))
# str=eval(input('enter dict: '))
# print('result ',sort(str))
# 	How  to  sort  dict  'a'  and  return  the  sorted  dict
# # End  of  the  function	
# How  to  read  dictionary
# How  to  call  sort()  function
# How  to  print  the  result



# [12/17, 3:13 PM] Srinivas Sir: # clear()  method  demo  program (Home  work)
# a = {10 : 20 , 30 : 40 , 50 : 60}
# print(a)#{10 : 20 , 30 : 40 , 50 : 60}
# a . clear()
# print(a)#{}
# del  a
# # print(a)#error



# [12/17, 3:13 PM] Srinivas Sir: # copy()  method demo  program  (Home  work)
# a = {'R' : 'Red' , 'G' : 'Green' , 'B' : 'Blue'}
# b = a . copy()
# print(b)#{'R' : 'Red' , 'G' : 'Green' , 'B' : 'Blue'}
# print(a  is  b)#f
# print(a  ==  b)#t



# [12/17, 3:15 PM] Srinivas Sir: #  keys()  method  demo  program
# a = {10 : 'Hyd' , 20 : 'Sec' , 15 : 'Cyb' , 18 : 'Pune'}
# b = a . keys()
# print(b)#dict_keys([10, 20, 15, 18])
# print(type(b))#class dictkeys
# for  x  in   b:
#         print(x)#10 20 15 18






# '''
# 1) What  does  keys()  method  do  --->  Returns  dict_keys  object  which  has  list  of  all  the  dictionary  keys
# [12/17, 3:16 PM] Srinivas Sir: # values()  method  demo  program




# a = {10 : 'Hyd' , 20 : 'Sec' , 15 : 'Cyb' , 18 : 'Pune'}
# b = a . values()
# print(b)#dict_values(['Hyd', 'Sec', 'Cyb', 'Pune'])
# print(type(b))#class dict_values
# for  x   in   b:
# 	print(x)#hyd sec cyb pune




# '''
# 1) What  does  values()  method  do  --->  Returns  dict_values  object  which  has  list  of  all  the  dictionary  values
# [12/17, 3:17 PM] Srinivas Sir: #  items()  method  demo  program





# a = {10 : 'Hyd' , 20 : 'Sec' , 15 : 'Cyb' , 18 : 'Pune'}
# b = a . items()
# print(b)#dict_items([(10, 'Hyd'), (20, 'Sec'), (15, 'Cyb'), (18, 'Pune')])
# print(type(b))##<class 'dict_items'>
# for  x   in   b:
#         print(x)'''(10, 'Hyd')
# (20, 'Sec')
# (15, 'Cyb')
# (18, 'Pune')'''
# for  x , y   in  b:
#         print(x , y , sep = ' ... ')
#         '''10 ... Hyd
# 20 ... Sec
# 15 ... Cyb
# 18 ... Pune'''




# '''
# 1) What  does  items()  method  do  --->  Returns  dict_items  object  which  has  list  of  tuples

# 2) What  are  the  two  elements  of  each  tuple ?  --->  (key , value)
# [12/17, 3:18 PM] Srinivas Sir: # Find  outputs (Home  work)





# a = {'AB' : 'Hyd' ,  'CD' : 'Sec' ,  'EF' : 'Cyb' ,  'GH' : 'Pune'}
# for  x , y   in  a . items():  
#        print(x , y , sep = ' ... ') 
# print()
# '''AB ... Hyd
# CD ... Sec
# EF ... Cyb
# GH ... Pune'''
# for  x , y   in  a . keys():  
#        print(x , y , sep = ' ... ')  
# print()	   '''
# A ... B
# C ... D
# E ... F
# G ... H'''
# for  x , y   in  a: 
#        print(x , y , sep = ' ... ')	 
# print()	''' A ... B
# C ... D
# E ... F
# G ... H  '''
# for  x , y , z   in  a . values():  
#        print(x , y , z , sep = ' ... ')








# # [12/17, 3:18 PM] Srinivas Sir: #  Find  outputs  (Home  work)
# a = {10 : 'Rama' , 20 : 'Sita' , 15 : 'Rajesh'}
# x , y , z = a . keys()
# print(x)
# print(y)
# print(z)
# print()#10 20 15
# x , y , z = a . values()
# print(x)
# print(y)
# print(z)
# print()#rama sita rajesh
# x , y ,  z = a . items()
# print(x)
# print(y)
# print(z)
# print()#(10, 'Rama')
# # (20, 'Sita')
# # (15, 'Rajesh')
# (rno1 , sname1) , (rno2 , sname2) , (rno3 , sname3) = a . items()
# print(rno1 , sname1)
# print(rno2 , sname2)
# print(rno3 , sname3)


# 10 Rama
# 20 Sita
# 15 Rajesh

# [12/17, 3:24 PM] Srinivas Sir: '''
# (Home  work)
# Write  a  program  to  determine  frequency  of  each  alphabet  in  the  string   in  alphabetical  order
# (ignoring  the  case)

# Let  input  be   RamA raO
# What  is  the  output ?  --->  {'A' : 3 , 'M' : 1 , 'O' : 1 , 'R' : 2}  in  alphabetical  order
# '''
# def   frequency(stri):
#     u=stri.upper()
#     s=set(u)
#     r=sorted(s)
#     a={}
    
#     for x in r:
#         if x.isalpha():
#             res=u.count(x)
#             a[x]=res
#     return a
# i=input('enter string')
# print('result',frequency(i))
# 	How  to  return  dict  consisting  of  each  alphabet  and  its  frequency 
# # End  of  function	
# How  to  read  string
# How  to  call  frequency()  function
# How  to  print  the  result





# [12/17, 3:57 PM] Srinivas Sir: # Find outputs (Home  work)
# a = [ ('R' , 'Red') , ('G' , 'Green') , ('B' , 'Blue')]
# b = {'Y' : 'Yellow', 'G' : 'Gray'}
# b . update(a)
# print(b)#{'Y': 'Yellow', 'G': 'Green', 'R': 'Red', 'B': 'Blue'}
# a . update(b)#error







# [12/17, 3:57 PM] Srinivas Sir: #  Find  outputs  (Home  work)
# a = [ (10 , 20 , 30) , (40 , 50 , 60) , (70 , 80 , 90)]
# b = {}
# # b.update(a)#error
# print(b)#{}
# c = [(10,) , (20,) , (30,)]
# # b . update(c)
# print(b)#{}




# [12/17, 4:05 PM] Srinivas Sir: # Find  outputs (Home  work)
# d = {x : x ** 3   for    x   in  range(5)}
# print(d)#{0: 0, 1: 1, 2: 8, 3: 27, 4: 64}
# print(type(d))#class dict






# [12/17, 4:05 PM] Srinivas Sir: # Find outputs   (Home  work)
# d = { x :  2 * x    for    x   in   range(5) }
# print(d)#{0: 0, 1: 2, 2: 4, 3: 6, 4: 8}







# [12/17, 4:06 PM] Srinivas Sir: # Find outputs  (Home  work)
# a = {10 : 'Rama' , 15 : 'Sita' , 18 : 'Rajesh' , 17 : 'Kiran' , 12 : 'Rama Rao'}
# b = { k :  v  for   k , v  in   a .items()   if    k % 2 != 0}
# print(b)#{15: 'Sita', 17: 'Kiran'}
# c = {k : a[k]   for   k   in    a    if   a[k] . startswith('R')}
# print(c)#{10: 'Rama', 18: 'Rajesh', 12: 'Rama Rao'}





# [12/17, 4:06 PM] Srinivas Sir: # Most  tricky  program
# # Find  outputs  (Home  work)
# a = { i : j   for   i   in   range(5 , 10)   for  j  in   range( i , 30)}
# print(a)#{5: 29, 6: 29, 7: 29, 8: 29, 9: 29}







# [12/17, 4:15 PM] Srinivas Sir: '''
# Write  a  program  to  convert  arabic  number  to   roman

# 1000 - M
# 900 -  CM
# 500 - D
# 400 - CD
# 100 - C
# 90 - XC
# 50 - L
# 40 - XL
# 10 - X
# 9 - IX
# 5 - V
# 4 - IV
# 1 - I

# Input :  3878
# Output : MMMDCCCLXXVIII
	

# 1) str = ''	 
#     n = 3878

# 2) x = 3878 // 1000 = 3
# 	str = '' + 'M' * 3 = 'MMM'
# 	n = 3878 % 1000 = 878
	
# 3) x = 878 // 900  = 0
# 	str = 'MMM' + 'CM' * 0 = 'MMM'
# 	n = 878 % 900 =  878
 
# 4) x = 878 // 500 = 	1
#     str =  'MMM' * 'D' * 1 = 'MMMD'
# 	n = 878 % 500 = 378
# '''
# def  arabic_roman(n):
# 	How  to  convert  arabic  number  to  roman  number  and  return  roman  number
# # End  of  the  function	
# How  to  read  arabic  number
# How  to  call  arabic_roman()  function
# How  to  print  the  result
# [12/17, 4:24 PM] Srinivas Sir: '''
# Write  a  program  to  convert  roman  number  to  arabic  number
 
# 1) Input :  VIII
#     Reverse  input : IIIV
#     prev = 5
#     sum = 0 + 1 + 1 + 1 + 5 = 8
# 	Output : 8

# 2) Input :  IX   
#     Reverse  input : XI
# 	prev = 1
# 	sum = 0 + 10 - 1 = 9
# 	Output : 9

# 3) Input : MCMXCIV
#     Reverse  input :  VICXMCM
# 	prev = 1000
# 	sum = 0  + 5 - 1 + 100 - 10 + 1000 - 100 + 1000 = 1994
# 	Output : 1994
	
# 4) What  should  be  done  if  the  value  of  char  is >=  prev ?  --->  Add  value  of  char  to sum
#                                                                                                                     and
# 																										   store  value  of  the  char  in prev																													

# 5) What  should  be  done  if  the  value  of  char  is <  prev ?  --->  Subtract  value  of  char  from  sum
#                                                                                                                    and
# 																										 store  value  of  the  char  in prev																																																							   
# '''
# def  roman_arabic(roman):
# 	How  to  convert  roman  number  to  arabic  number  and  return  arabic  number
# # End  of  the  function
# How  to  read  roman  number
# How  to  call  roman_arabic()  function
# How  to  print  the  resul
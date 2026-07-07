#conditions
#if-codition by using comparsion opertors
#<,>,<=,>=,!=,==
'''a = 10
b =20
if a<b:
    print("It is true")

a = 10
b =20
if a>b:
    print("It is true")

a = 5
b = 7
if a<b:
    print("It is true")

a = 5
b = 7
if a<=b:
    print("less")

a = 12
b =15
if a>=b:
    print("true")
    
    
a = 10
b = 10
if a==b:
    print("true")
a = "python"
if a =1q="python":
    ]=print("match"\

a = int(input("a value"))
b = int(input("b value"))
if a<b:
    print("It is true")'''

#if-condition by using logical opertors
#and,or,not
'''a = 3
b =6
if a<b and b>a:
    print("true")
a = 4
b =7
if a<=b and b>=a:
    print("true")
a = 9
b =12
if a!=b and b==a:
    print("true")
a = 2
b =4
if a<b or b>a
    print("true")
a =14
b =16
if a<=b or b>=a:
    print("true")
a = 5
b =7
if not a<b:
    print("true")
a = 3
b =6
if not a>b:
    print("true")
a = 3
b =6
if not a<b and  b>a:
    print("true")
a = 3
b =6
if not  a<b or b>a:
    print("true")'''

#if-condition by using identify operators
#is,is not
'''a = 4
if type(a) is int:
    print("is  int")
a = 4
if type(a) is not int:
    print("is  int")

a = 4.6
if type(a) is float:
    print("is  float")


a = 4.6
if type(a) is not float
    print("is  float")

a = "python"
if type(a) is str:
    print("is string")
a = 4+5j
if type(a) is complex:
    print("is  complex")
a = 4+5j
if type(a) is not int:
    print("is  ")complex

a = 4
if type(a) is bool:
    print("is  bool")

a = 4
if type(a) is not bool:
    print("is  bool")'''


#if-condition by using membership  opertors
'''a = 2,3,4,5,6,7,8
if 8 in a:
    print("true")
a = 2,3,4,5,6,7,8
if 8 not  in a:
    print("true")
a = int(input("a value"))
if 30 in a:
    print("true")
a = 2,3,4,5,6,7,8,9,10
b =int(input("value"))
if b  in a:
    print("qtrue")'''
#if else condition by using  comparsion
'''a = 4
b = 8
if a<b:
    print("less")
else:
    print("false")

a = 4
b= 8
if a>b:
    print("true")
else:
    print("false")'''

'''a = 4
b= 8
if a<=b:
    print("true")
else:
    print("false")'''

'''a = 4
b= 8
if a>=b:
    print("true")
else:
    print("false")'''

'''a = 4
b= 8
if a<=b:
    print("true")
else:
    print("false")'''

'''a = 4
b= 8
if a!=b:
    print("true")
else:
    print("false")'''

'''a = 4
b= 8
if a==b:
    print("true")
else:
    print("false")'''
#logical
#and
'''a = 4
b= 8
if a<b and a>b:
    print("true")
else:
    print("false")
#or
a = 4
b= 8
if a<b or a>b:
    print("true")
else:
    print("false")

#not
a = 4
b= 8
if  not a<b:
    print("true")
else:
    print("false")

a = 4
b= 8
if not a<b or a>b:
    print("true")
else:
    print("false")'''

#indentitify
#is
'''a = 4
if type(a) is int:
    print("is  int")
else:
    print("not int")

a = 4
if type(a) is float:
    print("is  float")
else:
    print("not float")

a = 78
if type(a) is  not int:
    print("is  int")
else:
    print("not int")
a = 7.8
if type(a) is  not float:
    print("is  float")
else:
    print("not float")'''

#membership
#in
'''a = 3,4,5,6,7,8
if 3 in a:
    print("is it there")
else:
    print("is not there")

a = 3,4,5,6,7,8
if 9 in a:
    print("is it there")
else:
    print("is not there")


a = 1,2,3,4,5
b= int(input())
if b in a:
    print("is it there")
else:
    print("is not there")'''

#if-elif-else
'''a = 4
b = 6
if a<b:
    print("less")
elif b>a:
    print("greater")

a = 4
b = 6
if a==b:
    print("less")
elif b<a:
    print("greater")
elif a!=b:
    print("not equal")

a = 4
b = 6
if a<b:
    print("less")
elif b>a:
    print("greater")
else:
    print("true")'''

'''a = 4
b = 6
if a<b and b<a:
    print("less")
elif not a<b or a>b:
    print("great")
else:
    print("correct")

a = 4
b = 6
if a<=b and b<=a:
    print("less")
elif not a<=b or a>=b:
    print("great")
else:
    print("correct")

a = 4
b = 6
if a==b and b!=a:
    print("less")
elif not a==b or b!=a:
    print("great")
else:
    print("correct")'''

#indentity
'''a = 4
if type (a) is int:
    print("is it int")
elif  type (a) is not int:
    print("is not int")
else:
    print("not satisfy")'''
#membership
'''a = 2,3,4,5,6,7
if 3  in a:
    print("is it there")
elif 8 not in a:
    print("is not there")
else:
    print("wrong")'''
#multiple-if conditions
#comparsion
'''a = 20
b = 40
if a<b:
    print("less")
if b>a:
    print("greater")
if a!=b:
    print("not equal")

a = 20
b = 40
if a==b:
    print("less")
if b>a:
    print("greater")
if a!=b:
    print("not equal")
else:
    print("true")'''

#logical
'''a = 20
b = 40
if a<b and b>a:
    print("less")
if b>=a or b<=a:
    print("greater")
if  not a!=b:
    print("not equal")'''

#indentify
'''a = 20
if type(a) is int:
    print("less")
if type(a) is not int:
    print("greater")
else:
    print("not equal")'''

#membership
'''a = 2,3,4,5,6
if 4 in a:
    print("is there")
if 8 not in a:
    print("is not there")'''

#nested if-coditions
'''a = 4
b = 9
if a<b:
    print("less")
    if b>a:
        print("greater")
a = 4
b = 9
if a>b:
    print("less")
    if b>a:
        print("greater")
a = 7
b = 11
if a!=b:
    print("true")
    if b==a:
        print("greater")

a = 7
b = 11
if a!=b:
    print("true")
    if b==a:
        print("greater")
    else:
        print("flase")

a = 13
b = 15
if a==b:
    print("true")
    if b>a:
        print("greater")
else:
    print("false")


a = 7
b = 11
if a!=b:
    print("true")
    if b==a:
        print("greater")
    else:
        print("false")
else:
    print("not true")

a = 20
b =25
if a! = b
    print("true")
    if b==a:
        print("greater")
        elif a<b:
            print("less")
        else:
            print("false")

a = int(input())
b = int(input())
if a!=b:
    print("true")
    if a==b:
        print("equal")
    elif b>a:
        print("greter")
    else:
        print("false")
else:
    print("program ends")'''
    





















    



 
    

    

    
    
    
    
    
    

    
    
    
    

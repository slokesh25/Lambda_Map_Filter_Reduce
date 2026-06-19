'''
adding =lambda n:n+10
print(adding)
print(adding(20))



multiply=lambda a,b,c:a/b*c
print(multiply(20,10,2))


#map with normal function
def add(n):
    return n+100
l=[10,20,30]
print(tuple(map(add,l)))


#map with lambda function
print(tuple(map(lambda n:n+100,l)))
l=[10,20,30]


s='12 34 56 78'
print(list(map(int,s.split())))


#input=10,20,30,40,50
#o/p=[10,20,30,40,50]
L=list(map(int,input().split(',')))
print(L)


#LAMBDA
#Even_Number
l=[1,2,3,4,5,6,7,8,9]
print(tuple(filter(lambda n:n%2==0,l)))


#REDUCE
#Max_Number
l=[10,20,30,40,50]
import functools
print(functools.reduce(lambda x,y:x if x>y else y,l))


#Min_Number
l=[20,50,20,42,64,91,15]
import functools
print(functools.reduce(lambda x,y:x if x<y else y,l))


#Sum_of_Numbers
l=[10,85,56,42]
import functools
print(functools.reduce(lambda x,y:x+y,l))


#Lengthiest_Words
s=input()
words=s.split()
import functools
print(functools.reduce(lambda x,y:x if len(x)>len(y) else y,words))

#Shortest_Words
s=input()
words=s.split()
import functools
print(functools.reduce(lambda x,y:x if len(x)<len(y) else y,words))


#Reverse_string
s=input()
import functools
print(functools.reduce(lambda x,y:y+x,s))
'''

#FlatTen
import functools
l=eval(input())
print(functools.reduce(lambda x,y:x+y,l))




















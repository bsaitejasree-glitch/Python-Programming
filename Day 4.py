Python 3.13.16 (tags/v3.13.16:cbc944f, Sep 30 2026, 19:17:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
# Variables
print(3+8)
11
a=10
print(a)
10
b=5
print(b)
5
c=11
print(c)
11
x=20
print(x)
20
z=70
print(z)
70
print(a+b)
15
a4=9
print(a4)
9
name="Sai"
print(name)
Sai
first_name="Sai Teja Sree"
last_name="Beechani"
print(first_name+last_name)
Sai Teja SreeBeechani
print(first_name+" "last_name)
SyntaxError: invalid syntax. Perhaps you forgot a comma?
print(first_name+" "+last_name)
Sai Teja Sree Beechani
print(first_name,last_name)
Sai Teja Sree Beechani
a,b=2,3
print(a,b)
2 3
a=3,b=8
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
a=3;b=7
print(a+b)
10
a=5
b=8
print(a+b)
13
a=6
print(a)
6
del a
print(a)
Traceback (most recent call last):
  File "<pyshell#34>", line 1, in <module>
    print(a)
NameError: name 'a' is not defined. Did you mean: 'a4'?
#by using del we can delete what ever we want to delete
#by using del we can delete what ever we want to delete
a,b=2,3
print(a,b)
2 3
b,a
(3, 2)
#swapping
a=10
b=5
b=a
a=b
print(a,b)
10 10
a,b=b,a
print(a,b)
10 10
a=10
b=5
a,b=b,a
print(a,b)
5 10
print(c)
11
print(C)
Traceback (most recent call last):
  File "<pyshell#53>", line 1, in <module>
    print(C)
NameError: name 'C' is not defined. Did you mean: 'c'?
print(Y)
Traceback (most recent call last):
  File "<pyshell#54>", line 1, in <module>
    print(Y)
NameError: name 'Y' is not defined
4=9
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
city="Vijayawada"
print(city)
Vijayawada
country="India"
print(country)
India
#Do not use keywords as Variables
if=2
SyntaxError: invalid syntax
else=4
SyntaxError: invalid syntax
@=5
SyntaxError: invalid syntax
$9
SyntaxError: invalid syntax
#do not use space as a variable
 a=9
 
IndentationError: unexpected indent
_e=9
print(_e)
9
#don't give spaces between two words
first name="sai"
SyntaxError: invalid syntax
first_name="sao"
print(first_name)
sao
#use case
fname="pooja"
lname="ch"
print(fname+lname)
poojach
print(fname+" "+lname)
pooja ch
print(fname,lname)
pooja ch
#multivariable indication
a,b=2,3
print(a+b)
5
print(a,b)
2 3
a=3,b=8
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
a=3;b=0
print(a+b)
3
a=5
b=9
print(a+b)
14
#unpacking
a,b,c,d=1,2,3,4
print(a,b,c,d)
1 2 3 4
a,b,e=,12,3,4,5,6,7
SyntaxError: invalid syntax
a=5,43,56
print(a)
(5, 43, 56)
a,b,c=10
Traceback (most recent call last):
  File "<pyshell#95>", line 1, in <module>
    a,b,c=10
TypeError: cannot unpack non-iterable int object
>>> a=b=s=10
>>> print(a,b,s)
10 10 10
>>> a,b,c=(2,3,4)
>>> print(a,b,s)
2 3 10
>>> a=2,3,4,5
>>> a,b,d=2,3,4,5,6
Traceback (most recent call last):
  File "<pyshell#101>", line 1, in <module>
    a,b,d=2,3,4,5,6
ValueError: too many values to unpack (expected 3)
>>> #Python is caseSensitive
>>> name="sai"
>>> Name="durga"
>>> NAME="charan"
>>> print(name)
sai
>>> print(Name)
durga
>>> print(NAME)
charan
>>> #delete keyword
>>> del a
>>> print(a)
Traceback (most recent call last):
  File "<pyshell#111>", line 1, in <module>
    print(a)
NameError: name 'a' is not defined. Did you mean: 'a4'?
>>> #swapping
>>> a=10
>>> b=30
>>> a,b=b,a
>>> print(a,b)
30 10

Python 3.13.16 (tags/v3.13.16:cbc944f, Sep 30 2026, 19:17:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#Data Types

a=4
type(a)
<class 'int'>
b=9.9
type(b)
<class 'float'>
c="Python"
type(c)
<class 'str'>
d="code"
type(d)
<class 'str'>
e='''SAI'''
type(e)
<class 'str'>
f=7i+5
SyntaxError: invalid decimal literal
f=7j+3
type(f)
<class 'complex'>
g=3+6j
type(g)
<class 'complex'>
h=9j
type(h)
<class 'complex'>
x=j #don't accept it because it will consider as string.
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    x=j #don't accept it because it will consider as string.
NameError: name 'j' is not defined
x='j'
type(x)
<class 'str'>
y=True
type(y)
<class 'bool'>
z=False
type(z)
<class 'bool'>

#Data Type Conversions
#int
int(8)
8
int(4.5)
4
int("pooja")
Traceback (most recent call last):
  File "<pyshell#31>", line 1, in <module>
    int("pooja")
ValueError: invalid literal for int() with base 10: 'pooja'
int(9j)
Traceback (most recent call last):
  File "<pyshell#32>", line 1, in <module>
    int(9j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
int(True)
1
int(False)
0

#float
float(3)
3.0
float(4.55)
4.55
float("Sai")
Traceback (most recent call last):
  File "<pyshell#39>", line 1, in <module>
    float("Sai")
ValueError: could not convert string to float: 'Sai'
float(9j)
Traceback (most recent call last):
  File "<pyshell#40>", line 1, in <module>
    float(9j)
TypeError: float() argument must be a string or a real number, not 'complex'
float(True)
1.0
float(False)
0.0
>>> 
>>> #string
>>> str(4)
'4'
>>> str(8.99)
'8.99'
>>> str('Durga')
'Durga'
>>> str(8j+6)
'(6+8j)'
>>> str(True)
'True'
>>> str(False)
'False'
>>> 
>>> #complex
>>> complex(3)
(3+0j)
>>> complex(7.99)
(7.99+0j)
>>> complex('code')
Traceback (most recent call last):
  File "<pyshell#55>", line 1, in <module>
    complex('code')
ValueError: complex() arg is a malformed string
>>> complex(9j)
9j
>>> complex(True)
(1+0j)
>>> complex(False)
0j
>>> 
>>> #boolean
>>> bool(3)
True
>>> bool(9.87)
True
>>> bool('Charan')
True
>>> bool(9j+6)
True
>>> bool(True)
True
>>> bool(False)
False

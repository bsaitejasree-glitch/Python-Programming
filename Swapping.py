Python 3.13.16 (tags/v3.13.16:cbc944f, Sep 30 2026, 19:17:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> # 1
>>> 
>>> a=10
>>> b=20
>>> temp = a
>>> a=b
>>> b=temp
>>> print("After Swapping:")
After Swapping:
>>> print("a=",a)
a= 20
>>> print("b=",b)
b= 10
>>> 
>>> # 2
>>> 
>>> a=10
>>> b=20
>>> a,b=b,a
>>> print("a=",a)
a= 20
>>> print("b=",b)
b= 10
>>> 
>>> # 3
>>> 
>>> a=10
>>> b=20
>>> a=a+b
>>> b=a-b
>>> a=a-b
>>> print("a =", a)
a = 20
>>> print("b =", b)
b = 10
>>> 
>>> # 4
>>> 
>>> a = 10
>>> b = 20
>>> print("Before swapping: a = {}, b = {}".format(a, b))
Before swapping: a = 10, b = 20
>>> a, b = b, a
>>> print("After swapping: a = {}, b = {}".format(a, b))
After swapping: a = 20, b = 10

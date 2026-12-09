Python 3.13.16 (tags/v3.13.16:cbc944f, Sep 30 2026, 19:17:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#identify operators
# is, is not

a=5
type(a) is int
True
type(a) is not int
False
type(a) is not float
True

#membership operators
# in, not in
a=2,3,4,5,6,7,8,9,10
10 in a
True
5 not in a
False
20 in a
False
20 not in a
True

#bitwise operator
# &,|,~,^,<<,>>

a=3
b=5
a&b
1
bin(3)
'0b11'
bin(5)
'0b101'

a=2
b=4
bin(2)
'0b10'
bin(4)
'0b100'
a&b
0

#or
a=3
b=6
a|b
7
bin(a)
'0b11'
bin(b)
'0b110'

a=5
b=7
>>> a|b
7
>>> 
>>> a=2
>>> b=8
>>> a|b
10
>>> #not
>>> a=4
>>> ~a
-5
>>> -(a+1)
-5
>>> b=-3
>>> ~b
2
>>> 
>>> #xor (^)
>>> a=3
>>> b=4
>>> a^b
7
>>> 
>>> #leftshift(<<)
>>> a=5
>>> a<<2
20
>>> 
>>> a=7
>>> a<<3
56
>>> 
>>> #rightshift (>>)
>>> a=7
>>> a>>2
1
>>> a=8
>>> a>>2
2

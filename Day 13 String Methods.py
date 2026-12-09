Python 3.13.16 (tags/v3.13.16:cbc944f, Sep 30 2026, 19:17:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
# 6. UpperCase()

a="Codegnan"
a.upper()
'CODEGNAN'

# 7. LowerCase()

b="PYTHON"
b.lower()
'python'

# Should not do
c="python course"
c.upper("p")
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    c.upper("p")
TypeError: str.upper() takes no arguments (1 given)
c.upper(0)
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    c.upper(0)
TypeError: str.upper() takes no arguments (1 given)

# but we can do like this
c[0].upper()
'P'
c.capitalize()
'Python course'
c.title()
'Python Course'
d="I am in class"
d.title()
'I Am In Class'
d.capitalize()
'I am in class'

# To find true are false we can use this conditions.

a="hello"
a.isupper()
False
a.islower()
True
a.isalpha()
True
a.isdigit()
False

b="hello world"
b.isalpha()
False
# Here b.isalpha is false due to space is not an alphabet.

c="helloworld"
c.isalpha()
True
d=1234
d.isdigit()
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    d.isdigit()
AttributeError: 'int' object has no attribute 'isdigit'
d="1234"
d.isdigit()
True

a="pooja123"
a.isalnum()
True
b="pooja"
a.isalnum()
True
a="pooja123"
a.isalnum()
True
a="pooja@123"
a.isalnum()
False
b.isalnum()
True

a="data science"
a.startswith("d")
True
a.endswith("e")
True

# 8. strip()
        # this is used to remove the spaces.
        
        # types of strips --> lstrip() removes left side spaces.    rstrip() removes right side spaces.
        
a="     pooja       "
a.strip()
'pooja'
a.lstrip()
'pooja       '
a.rstrip()
'     pooja'


# 9. split()
a="python java c c++"
a.split()
['python', 'java', 'c', 'c++']
b="I am learning python"
b.split()
['I', 'am', 'learning', 'python']


# 10. join()

a="hi","hello","how","are","you"
"".join(a)
'hihellohowareyou'
" ".join(a)
'hi hello how are you'
"k".join(a)
'hikhellokhowkarekyou'
b="hello"
"k".join(b)
'hkeklklko'
"-".join(a)
'hi-hello-how-are-you'
".".join(b)
'h.e.l.l.o'

# 11. formating  --> adding an additional string

a=3
b=6
print(a+b)
9
print("The sum is",a+b)
The sum is 9
print("the sum is,a+b)
      
SyntaxError: unterminated string literal (detected at line 1)
print("the sum is,a+b")
the sum is,a+b

city="Vijayawada"
print("city is",city)
city is Vijayawada


# 12. concatenation --> adding of two strings.
a="Python"
b="course"
print(a+b)
Pythoncourse
a="code"
b="gnan"
print(a+b)
codegnan
a="pooja"
b="ch"
>>> print(a+" "+b)
pooja ch
>>> print(a.title()+" "+b.title())
Pooja Ch
>>> print((a+" "+b).title())
Pooja Ch
>>> 
>>> # 13. format
>>> a="sai"
>>> b="durga"
>>> print("hello",a+b)
hello saidurga
>>> print("hello {}{}".format(a,b))
hello saidurga
>>> print("hello {} {}".format(a,b))
hello sai durga
>>> print("hello {} hello{}".format(a,b))
hello sai hellodurga
>>> print("hello {} hello {}".format(a,b))
hello sai hello durga
>>> 
>>> # 14. fstring
>>> a="prabhanjani"
>>> b="Ganesh"
>>> print(f"hello {a}{b}")
hello prabhanjaniGanesh
>>> print(f"hello {a} {b}")
hello prabhanjani Ganesh
>>> print(f"hello {a} hello {b}")
hello prabhanjani hello Ganesh
>>> print(f"hello {a}\nhello{b}")
hello prabhanjani
helloGanesh
KeyboardInterrupt
>>> print(f"hello {a}\nhello {b}")
hello prabhanjani
hello Ganesh
>>> print(f"hello {a}\thello {b}")
hello prabhanjani	hello Ganesh

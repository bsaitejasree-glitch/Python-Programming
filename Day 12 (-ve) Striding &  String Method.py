Python 3.13.16 (tags/v3.13.16:cbc944f, Sep 30 2026, 19:17:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
a="Python Course"
a[-1:-12:-3]
'eu h'
a[-1:-13:-4]
'eoo'
a[-1:-13:-4]
'eoo'
a[-2:-10:-4]
'sC'
a[-5:-13:-1]
'oC nohty'

#don't

a="Python Course"
a[8:3:1]
''
a[3:8:1]
'hon C'

# to reverse a string with out using reverse method

a[::-1]
'esruoC nohtyP'
# exact word

a[::1]
'Python Course'


# String Methods

# 1. len()
a="codegnan"
len(a)
8
b="Python Course"
len(b)
13
a=""
len(a)
0
c=" "
len(c)
1

# 2. count()

a="twinkle twinkle little star"
a.count("twinkle")
2
a.count("t")
5
a.count(" ")
3
a.count("s")
1

a="Codegnan it solutions"
a.count("Codegnan")
1
a.count(" ")
2
a.count("s")
2
a.count("o")
3
a.count("O")
0

# 3. find a string

a="Python"
a.find("t")
2

a="Hello"
a.find("l")
2
b.find("s")
11
a.find("s")
-1
>>> 
>>> # 4. escape sequences
>>> 
>>> #\n -> new line
>>> #\t -> tab space
>>> a="name\nmobileno\nmailid\ncollege\nbranch"
>>> print(a)
name
mobileno
mailid
college
branch
>>> a="name\tmobileno\tmailid\tcollege\tbranch"
>>> print(a)
name	mobileno	mailid	college	branch
>>> a="Name:SAI TEJA SREE\nMobile.No:9849666221\nMailId:saitejasreeb@gmail.com\nCollege:KL University\nBranch:CSE"
>>> print(a)
Name:SAI TEJA SREE
Mobile.No:9849666221
MailId:saitejasreeb@gmail.com
College:KL University
Branch:CSE
>>> a="Name:SAI TEJA SREE\tMobile.No:9849666221\tMailId:saitejasreeb@gmail.com\tCollege:KL University\tBranch:CSE"
>>> print(a)
Name:SAI TEJA SREE	Mobile.No:9849666221	MailId:saitejasreeb@gmail.com	College:KL University	Branch:CSE
>>> 
>>> # 5. replace()
>>> a="Wait until you succeed"
>>> a.replace("Wait","Work")
'Work until you succeed'
>>> a
'Wait until you succeed'
>>> b="Java is very easy"
>>> b.replace("Java","Python")
'Python is very easy'

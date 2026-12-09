Python 3.13.16 (tags/v3.13.16:cbc944f, Sep 30 2026, 19:17:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#Indexing

# 1. Positive Indexing

a="Vijayawada"
a[2]
'j'

a[5]
'a'

a[0]
'V'
a[1]
'i'
a[2]
'j'
a[3]
'a'
a[4]
'y'
a[5]
'a'
a[0]+a[1]+a[2]+a[3]+a[4]+a[5]
'Vijaya'

a="I am in Class"
a[8]+a[9]+a[10]+a[11]+a[12]
'Class'
a[5]+a[6]
'in'
a[2]+a[3]
'am'
a[1]
' '
a[4]
' '
>>> a[7]
' '
>>> a[1]+a[4]+a[7]
'   '
>>> a[0]
'I'
>>> 
>>> a="I am learning Python  fullstack
SyntaxError: unterminated string literal (detected at line 1)
>>> a="I am learning Python  fullstack"
>>> a[14]+a[15]+a[16]+a[17]+a[18]+a[19]
'Python'
>>> a[22]+a[23]+a[24]+a[25]+a[26]+a[27]+a[28]+a[29]+a[30]
'fullstack'
>>> a[5]+a[6]+a[7]+a[8]+a[9]+a[10]+a[11]+a[12]
'learning'
>>> 
>>> a="Time is very precious"
>>> a[0]+a[1]+a[2]+a[3]
'Time'
>>> a[8]+a[9]+a[10]+a[11]
'very'
>>> a[13]+a[14]+a[15]+a[16]+a[17]+a[18]+a[19]+a[20]
'precious'
>>> 
>>> # 2. Negative Indexing
>>> 
>>> a="Vizag is a city of Destiny
SyntaxError: unterminated string literal (detected at line 1)
>>> a="Vizag is a city of Destiny"
>>> a[-12]+a[-13]+a[-14]+a[-15]
'ytic'
>>> a[-15]+a[-14]+a[-13]+a[-12]
'city'
>>> a[-7]+a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'Destiny'
>>> a[-26]+a[-25]+a[-24]+a[-23]+a[-22]
'Vizag'

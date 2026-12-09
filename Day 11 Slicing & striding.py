Python 3.13.16 (tags/v3.13.16:cbc944f, Sep 30 2026, 19:17:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
# Slicing

a="codegnan"
a[0:3]
'cod'
a[0:4]
'code'
a[4:8]
'gnan'
a[:4]
'code'
a[4:]
'gnan'

a="Work until you succeed"
a[5:10]
'until'
a[11:14]
'you'
a[0:4]
'Work'
a[15:22]
'succeed'
b="I am learning Python course"
b[16:22]
'thon c'
b[14:20]
'Python'
b[21:27]
'course'
b[5:10]
'learn'

#Negative Slicing

a="Simple is Better than complex"
>>> a[-19:-13]
'Better'
>>> a[-29:-23]
'Simple'
>>> a[-7:]
'complex'
>>> 
>>> #Striding
>>> 
>>> #Positive Striding
>>> 
>>> a="Data Science"
>>> a[::]
'Data Science'
>>> a[::2]
'Dt cec'
>>> a[::1]
'Data Science'
>>> 
>>> a="Cloud Computing"
>>> a[::3]
'CuCpi'
>>> a[::5]
'C u'
>>> a[::6]
'CCi'
>>> a[5:]
' Computing'
>>> a[:9]
'Cloud Com'
>>> a[6:11]
'Compu'
>>> 
>>> a="Machine Learning"
>>> a[1:10:2]
'ahn e'
>>> a[2:14:3]
'cnLr'
>>> a[0:15:4]
'MiLn'
>>> a[3:13:5]
'hL'
>>> a[4:14:6]
'ia'
>>> a[0:12:2]
'McieLa'

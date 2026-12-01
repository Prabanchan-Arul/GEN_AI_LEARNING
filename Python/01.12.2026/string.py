# String
'''
Strings are sequence of character enclosed with a single ,double or triple quotes
'''
# example
Name = 'Prabanchan Arul'
Message = "Hello"
C = '''this is my 5th day of learning python'''

# print(Name,Message,C)


# esacpe characters : \n,\t,\\,\',\""
'''
print(Name,"\n",Message)
print(Name,"\t",Message)
print(Name,"\\",C)
print(Name,"\'",C)
print(Name,"\"",C) '''

path =r"P:\GEN_AI_LEARNING"
#print(path)

# type(),len(),str()
'''a = "praba"
print(type(a))
print(len(a))
b = 1126
c=str(b)
print(type(c))

name =  ""
email = None
print(type(name))
print(type(email))
'''

# indexing
# example
# Hello
# positve index -> H -0,e-1,l-2,l-3,o-4
# negative index -> h=-5,e=-4,l=-3,l=-2,o=-1

# example
data = "hello"
'''print(data[0])
print(data[1])

print(data[-1])
print(data[-5])'''

# slicing
'''Full_name = "prabanchan Arul"
print(len(Full_name))
print(Full_name[:])
print(Full_name[::])
print(Full_name[::2])
print(Full_name[::-1])
print(Full_name[::-2])'''

# iterate using for loop
email = "prabanjanarul2005@gmail.com"
'''for i in email:
    print(i)'''

#enumerate
'''for index,e in enumerate(email):
    print(index,e)
print(len(email)) # index value = len-1
'''

# modify the string 
'''name="python"
new_name = "j" + name[1:] # string is inmutable
print(new_name)
'''

# concatenation
fn = "prabanchan arul"
ln = "ARUL"
full_name = fn+" "+ln
# print(full_name)

# repetition
'''print((full_name + " ")*3)'''

# string methods Upper(),Lower(),title(),capitalize(),casefoad()
'''print(fn.upper())
print(ln.lower())
print(fn.capitalize())
print(fn.title())

# casefold
var = "data engineering"
if var == "Data":
    print("found")
else:
    print("not found")
'''
# searching methods find(),index(),count(),startswith(),endswith(),in
# example
data = "   gen ai  "
'''print(data.find("gen"))
print(data.index("a"))
print(data.count("a"))
print(data.startswith("a"))
print(data.endswith("i"))
'''
#strip(),lstrip(),rstrip()
'''print(data.strip())
print(data.rstrip())
print(data.lstrip())'''

#replace(),split(),rsplit(),partition(),rpartition()
'''print(data.replace("gen ai","python"))
print(data.split())
var ="im-mutabli-ty"
print(var.split("-"))
print(var.rsplit("-"))
print(var.partition("-"))
print(var.rpartition("-"))
'''

# joining methods
# 1.join()
# example
var_1 = ["common","example","exercise"]
result = "@".join(var_1)
print(result)

# checking methods
# 1.is_alpha()
# 2.isspace()
# 3.isdigit()
# 4.istitle()
# isnumeric()
# isdecimal()
# isnull()

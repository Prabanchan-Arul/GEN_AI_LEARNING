# tuple
new_tup = ()
tup2 = (3,5,6.7,"praba","arul","sakthi")
print(tup2,type(tup2))

b = 1,2,3,4,5
print(type(b))

# read
print(tup2[4])
print(tup2[3:6])
print(len(tup2))

# count
print(tup2.count("arul"))

# index
print(tup2.index("arul"))

# memebership
print("arul" in tup2)

# concatenation
tup1 = ("latha","kani","praba")
tup3 = ( "arul","Lakshmi","vijay")
tup4 = tup1 + tup3
print(tup4)

# repetition
print(tup1 * 2)

# max and min
print(max(b))
print(min(b))

# enumerate
for index,n in enumerate(tup2):
    print(index,n)

# for loop
for i in tup2:
    print(i, end = " ")

# while loop
i = 0
while(i<len(b)):
    print(b[i])
    i+=1

# packing and unpacking
student = 1,"Prabanchan","GEN AI"
print(student)

s_id, Name, Course = student
print(s_id,type(s_id))
print(Name)
print(Course)

# extended Unpacking
n = 1,2,3,4,5,6,7,8,9,10
a,*b,c =n
print(a)
print(b)
print(c)

# nested tuple
a = (
    [1,2,3],
    ("praba","gen Ai"),
    ("arul","business man"))
print(a)

d = list(a)
print(type(d))
print(d)

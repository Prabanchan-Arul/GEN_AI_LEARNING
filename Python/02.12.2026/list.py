# list creation
'''empty =[]
num = [1,2,3,4]
char = ['a','b','c']
str1 = ["praba","sakthi"]
mixes_list = [1,"kesavan",0.98,True]

print(type(empty))
'''
# read list
# using index
bike = ["rx100","R2","duke","s1000rr"]
'''print(bike[1])

# slicing
print(bike[::-2])

# update
bike[0] = "ktm"
print(bike)

# delete
del bike[2]
print(bike)

# list methods
# append
bike.append("triumph")
print(bike)
'''
# extend
bike.extend(["RE","honda"])
print(bike)

# insert
bike.insert(2,"pulsar")
print(bike)

# remove
bike.remove("R2")
print(bike)

# pop
bike.pop(2)
print(bike)

#index
print(bike.index("pulsar"))

# count
print(bike.count("pulsar"))

# sort
num = [4,7,1,3,2,9,6,10,5,8]
sorted_num = num.sort()
print(num)

num.sort(reverse = True)
print(num)

eg = "hello world"
list_1 = list(eg)
print(list_1,type(list_1))

# reverse
num.reverse()
print(num)

#clear
num.clear()
print(num)


#list operations
# concatenation
f_name = ["prabanchan","sakthi"]
l_name = ["arul","kannan"]
full_name = f_name +l_name
print(full_name)

# repetition
num_1 =[1,2,3,4]
print(num_1*2)


# membership
print(4 not in num_1)

# length
print(len(num_1))

# loop ieration
# for loop
for n in num_1:
    print(n)

# while loop
i = 0
while(i<len(num_1)):
    print(num_1[i])
    i+=1
# enumerate
for index,n in enumerate(num_1):
    print(index,n)

# list comprehension
marks = [95,78,90,34,56,30,67,88]
print("actual mark is:",marks)
result = [n+5 for n in marks]
print(result)

# filter
res = [a for  a in marks if a>50]
print(res)

# nested list
list_2 = [
    ["praba","GENAI"],
    ["gautam","GENAI"],
    (1,2,3)]
print(list_2,type(list_2))
list_2[0][1] = "AI Engineer"
print(list_2)

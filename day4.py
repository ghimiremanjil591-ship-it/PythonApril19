

#mutable and immutable


print("--------------List-------------")

a = [1,2,3,4,5]
print(type(a))
data = ["hello",1,True,1.5]
print(type(data))
print(data)
print(data[0])
print(len(data))
print(data[-1])
#command and back slash

teachers = ['Nasir', 'Irfan', 'Haris', 'Sheraz', 'Farhan', 'Khalil', 'Haris', 'Ihsan']
print(teachers[1:5])
print(teachers[1:])
print(teachers[:5])
print(teachers[1:5:2])

# append
a = [1,2,3]
a.append(5)
a.append(6)
print(a)

item=[]
item.append(12)
item.append(13)
print(item)

# insert
item = ["Ram","Shyam","Hari","Manjil"]
item.insert(1,"Manoj")
print(item)

item.insert(99,"Sita")
print(item)

# extend
a = [1,2,3,4]
b = [5,6,7,8]
b.extend(a)
print(b)
a.extend(b)
print(a)


# concat
a = [1,2,3,4]
b = [5,6,7,8]
c = a+b
print(c)
print(a,b)

# delete
data = [1,2,3,4,5]
del data[0]
print(data)

#pop
remove_data = data.pop()
print(data)
print(remove_data)

# remove
a = [1,2,3,4,5]
a.remove(4)
print(a)
a = [1,2,2,3,3,4,4]
a.remove(2)
print(a)

# clear
data = ["Ram","Shyam","Hari","Gita"]
data.clear()
print(data)


data = ['Ram','Shyam','Hari','Gita']
print(data.count('Ram'))
print(data.index('Shyam'))

data.sort()
print(data)
data = ['Ram','Shyam','Hari','Gita']
data.reverse()
print(data)

data.sort(reverse=True)
print(data)

b = [5,6,7,7,[1,2,3]]
print(len(b))
print(b[4][1])
item = b[4]
print(item[1])
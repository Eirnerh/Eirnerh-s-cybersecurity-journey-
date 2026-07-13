#Iterable objects ---> tese are objects that holds multipe values and e access these valaues eiher using keys or indexes
# Tuple --> ()
# List -->[]
# Dictionary --> {}

# Tuple 
#Tuples are created using the normal bracket
# They cannot be changed after creation
# The tuple is accessed using an index

my_first_object = ('Caleb', 20.34,20,True,False, 45, 22.1, 'fire')
type(my_first_object)
# forward index
print(my_first_object[0])
print(my_first_object[1])
print(my_first_object[2])

# Backard index
print(my_first_object[-1])
print(my_first_object[-2])
print(my_first_object[-3])


# Forward range index
print(my_first_object[0:3]) # [start:stop]
print(my_first_object[1:3]) # [start:stop]
Caleb
20.34
20
fire
22.1
45
('Caleb', 20.34, 20)
(20.34, 20)
my_turple = (1, 2, 3, 4, 5, 6)
print(my_turple[0:3]) # [start:stop]
print(my_turple[2:3]) # [start:stop]
print(my_turple[3:3]) # [start:stop]

print(my_turple[::1]) # [start:stop:step]
print(my_turple[1:5:2]) # [start:stop:step]

# Backward range index
print(my_turple[::-1]) 
print(my_turple[:-5:-1]) 
# start ---> not given so it defaults to the beginning
# stop = --> converts the positive index(1) value 2 [boundary marker,neve comes out as a result.]
# step = --> takes one backward step
(1, 2, 3)
(3,)
()
(1, 2, 3, 4, 5, 6)
(2, 4)
(6, 5, 4, 3, 2, 1)
(6, 5, 4, 3)
p(1, 2, 3, 4, 5, 6)
print(my_turple[0:])
(1, 2, 3, 4, 5, 6)


#List
#Lists are created using square brackets
# They can be changed after creation
# They are called using indexes

countries = ["Nigeria", "Argentina","Uganda", "Togo", "Chad", "Niger", "Japan"]
type(countries)

#forward index
print(countries[2])

#Backward index
print(countries[-6])
# Forward range index
print(countries[::2])
#Backward range index
print(countries[::-3])
Uganda
Argentina
['Nigeria', 'Uganda', 'Chad', 'Japan']
['Japan', 'Togo', 'Nigeria']
print("Caleb" in my_first_object)
True
#Adding a value to a list
countries.append("Mexico")
print(countries)
['Nigeria', 'Argentina', 'Uganda', 'Togo', 'Chad', 'Niger', 'Japan', 'Mexico', 'Morocco', 'India', 'China', 'Spain']
# Adding a list to a list

countries.extend(["Morocco","India", "China", "Spain",])
students = ["Babara", "Cynthia","Mercy", "Solomon", "Henry"]

print(f"firstname:{students[0]}")
print(f"lastname:{students[0]}")
print(f"Total students:{str(len(students))}")
firstname:Babara
lastname:Babara
Total students:5
print(len(students))
print(len(countries))
print(len("Henry"))
5
12
5

# create empty list
my_list = []

# append elemets to list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# insert 15 at second position
my_list.insert(1, 15)

# extend my_list with another list
new_list = [50, 60, 70]

my_list.extend(new_list)

# remove last element
my_list.pop()

# sort in ascending order
my_list.sort()

# find and print the index of 30
print (my_list.index(30))


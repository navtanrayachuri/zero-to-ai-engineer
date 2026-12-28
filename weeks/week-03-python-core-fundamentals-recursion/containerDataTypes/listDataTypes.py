# declaim list list of studentsss names
studentNames = ["zephyrous","mack","caramel","char"]
print(type(studentNames))# returns class list type
print(studentNames) # returns ["zephyrous","mack","caramel","char"]
print(studentNames[2])
studentNames.append("aries") # adds aries to end of list
print(studentNames)
studentNames.insert(1, "Hestia") # insert hestia between 0&1
print(studentNames)
print(len(studentNames))
print(len(studentNames)-1)

for studentName in studentNames:
    print(studentName)



'''2. Slice master (indexing)
From nums = [10, 20, 30, 40, 50, 60], use only slicing to get:
 the first three, 
 the last two, 
 every second item, and 
 the whole list reversed.
Experiment: compare nums[10] with nums[2:10]. Why does only one crash?'''

nums = [10, 20, 30, 40, 50, 60]
print(nums[len(nums)-2:len(nums)]) #returns the last 2 values of the array

#get every seckond number in array adn print it out
i = 1
for num in nums:
    if i < len(nums):
        print(nums[i])
        i += 2

print("***")
#get every number from greatest index value of the array to the least value of array
i = len(nums)-1
for num in nums:
    if i>0:
        print(nums[i])
        i -= 1

'''4. Copycat trap (how lists live in memory)

a = [1, 2, 3]
b = a
c = a.copy()
b.append(4)

Predict a, b and c before printing them.
Experiment: print a is b and a is c, then explain the result in one sentence.'''

a = [1, 2, 3] #initilize list
b = a #assigning list a to b
c = a.copy() #copy list a to list c
b.append(4) #adds 4 to end of b

print(a)
print(b)
print(c)

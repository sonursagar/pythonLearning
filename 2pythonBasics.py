import random
a = 10
b = 20
c = a+b 

print(c) # we use print to Print any thing in the Terminal

e = [5,1,3,4,2] # this is list/ array
print(len(e)) # we can get the length of the array using len
print(max(e)) # to print max number from the array
print(min(e)) # to Print the min number from the array


#WE use if like this
if (a>=10):
    print('valid')
else:
    print('Not Valid')


#If with elseif
if (a>10):
    print('valid')
elif(a==10):
    print('its okay')
else:
    print('Not Valid')

# using range in for loop
e = [5,1,3,4,2] 
for i in range(len(e)):
    print(e[i])

#we use random.randInt to generate a Random integer we have to pass the lowest and highest number in as parameter
random_index = random.randint(0,len(e)-1)

print(random_index, e[random_index])
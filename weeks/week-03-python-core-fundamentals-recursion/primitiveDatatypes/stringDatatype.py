# starting with primitive data types - bool, int, string, float
from tabulate import tabulate
import string
from string import capwords

name = "navtan"    #name is a variable that contains a string value "navtan"
firstName = "navtan"    # firstName uses camel notation
last_name = "rayachuri" # lastname uses snake notation
# concatination 3 strings together
full_name = firstName +" "+ last_name
id = 9
#name_withiD = id+name
print(str(id)+name)
# str is a class inbuilt class with upper method that provides upper emthod that provides any given string o upper case
full_name_upper = str.upper(full_name)
print(full_name_upper)
#give int that is represantive of the occurences a spicic string in another
print(str.count(name, "a"))
# turn all lower to upper and wiceversa
print(str.swapcase(name))


print("Value     |capitalize|find      |isalnum   |casefold  |islower   |isalpha   |isascii   |isupper   |isdigit   |isprintable\n"
      "_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_-_\n"
      "Navtan    |"+str.capitalize(name)+"    |"+str(str.find(name, "a"))+"         |"+str(str.isalnum(name))+"      |"+str(str.casefold(name))+"|")#++"|"++"|"++"|"++"|"++"|"++"|"++""++""++""++""++""++""++"")









#cap first letter
print(str.capitalize(name))
#finds the first index of the given string
print(str.find(name, "a"))
# check to see if num
print(str.isalnum(name))
# check to see if its a float
print(str.casefold(name))
#check to see if all is lower
print(str.islower(name))
#check to see if in alfabitical order
print(str.isalpha(name))
# check to see if chracters are ASCII
print(str.isascii(name))
# check to see if anything is upper case
print(str.isupper(name))
# check to see iff its a digit
print(str.isdigit(name))
#check to see if in table format
print(str.isprintable(name))

#decared varible population to it
population = 12345
print(type(population))




# assign data
a = [
    [str((population).bit_length()), "Delhi"],

]

# create header
headers = ["minum bits", "City"]

print(tabulate(a, headers=headers, tablefmt="grid"))

num = "4"
print(int(num)+5)
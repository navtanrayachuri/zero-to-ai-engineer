#declare float variable rateOfIntrest with initial value 12.5%
rateOfIntrest = 0.125 # initilized 0.125 value to floa variable rateOfIntrest
print(rateOfIntrest)

#apply different top 5 operations on rateOfIntrest (int) variable
print(type(rateOfIntrest)) # will return float type class

print(abs(rateOfIntrest)) # return 0.125
print(pow(rateOfIntrest, -1)) #return 1/0.125
print(round(rateOfIntrest)) # round to 0
print(sum([3.5, 4.8, rateOfIntrest])) # return the sum of all
print(str(rateOfIntrest)+" rate of intrest")
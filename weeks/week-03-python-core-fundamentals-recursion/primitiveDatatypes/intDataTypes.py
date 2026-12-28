#declare int variable balance with initial value 24K
bal = 24000
print(bal)

#apply different top 5 operations on balance (int) variable
print(type(bal)) # will return int type class

print(abs(bal))
print(pow(bal, -1)) #return 1/24000
print(min(12, 56, bal)) # return 12
print(max(0, 13, bal)) # return 24000


'''student will input theri score and i would dertime what grade it would be'''

score = int(input("Enter your Score: "))
grade = "A"
if score<0: grade="are you kiddinig?"
elif score<60: grade = "F"
elif score<70: grade = "D"
elif score<80: grade = "C"
elif score<90: grade = "B"

print(grade)


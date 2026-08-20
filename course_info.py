#Author: Lemart

courseName = input("Enter course name: ")
numOfModules = int(input("Enter the amount of modules: "))
favoriteTopic = input("Enter your favorite topic: ")

print("\n") #prints a break line

print(courseName)
print(type(courseName))
print(numOfModules)
print(type(numOfModules))
print(favoriteTopic)
print(type(favoriteTopic))

StudyHour = 5
totalsStudyHour = StudyHour * numOfModules

print("Total study hours: " , totalsStudyHour)

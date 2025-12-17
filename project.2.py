# Basic Triangle Pattern

print("Triangle Pattern  \n")
print()


for i in range(1,6):
    for j in range(5-i):
        print(" ", end="")
    for k in range(i):
        print("*", end="")
    print('\n')



#Inverted TTriangle Pattern
print("Inverted Triangle Pattern  \n")
print()

for i in range(6,1,-1):
    for j in range(i, 1, -1):
        print(" ", end="")
    print('\n')
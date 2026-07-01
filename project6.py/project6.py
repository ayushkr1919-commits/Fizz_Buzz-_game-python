#Fizz buzz game
# the number is divisible by 3 and 5 is fuzz bzz and fizz for 3 and buzz for 5

print("lets start the fizz buzz game",end = '\n\n')
t = int(input("please enter the end range of the game: "))
p = t + 1
p = int(p)
for i in range(1,p):
    if (i%3 == 0 and i%5 == 0):
        print(i,"= Fizz Buzz")
    else:
        if(i%3 == 0):
            print(i,"=Fizz")
        elif(i%5 == 0):
            print(i,"=Buzz")
        else:
            print(i)
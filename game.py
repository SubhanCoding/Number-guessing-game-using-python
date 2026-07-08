import random
attempts=7
x=random.randrange(1,10)
print("You have",attempts,"attempts")
while attempts>0:
 y=int(input("Enter your guess number b/w 1-10 "))
 if x>y:
    print("computer guess is",x,"Your guess is low")
 elif x<y:
    print("computer guess is",x,"Your guess is high")
 else:
    print("Congratulations")
    print("computer guess is",x,"Your guess is corrected")  
    print("You won the Game")    
 attempts -=1
 print("Your remaining attempts is ",attempts) 
print("Game over")   
'''
1 for snake
-1 for water
0 for gun
'''
import random
computer= random.choice([-1,1,0])
youstr=input("Enter your choice (s for snake,w for water,g for gun) : ")
youdict={"s":1,"w":-1,"g":0}
you=youdict[youstr]
reversedict={1:"snake",-1:"water",0:"gun"}
print(f"you choose {reversedict[you]}\ncomputer choose {reversedict[computer]}")
# you=int(input("Enter your choice : "))

if(computer==you):
    print("its a draw ")
else:
    # if((computer-you)==-1 or(computer-you)==2 ):
    #     print("you loose")
    # else:
    #     print("you win")
    if(computer==-1 and you==1):
        print("You win")
    elif(computer==-1 and you==0):
        print("You lose")
    elif(computer==1 and you==-1):
        print("You lose")
    elif(computer==1 and you==0):
        print("You win")
    elif(computer==0 and you==1):
        print("You lose")
    elif(computer==0 and you==-1):
        print("You win")
    else:
        print("something went wrong")


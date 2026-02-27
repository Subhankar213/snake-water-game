 # if((computer-you)==-1 or(computer-you)==2 ):
    #     print("you loose")
    # else:
    #     print("you win")
import random
computer= random.choice([-1,1,0])
youstr=input("Enter your choice : ")
youdict={"s":1,"w":-1,"g":0}
you=youdict[youstr]
reversedict={1:"snake",-1:"water",0:"gun"}
print(f"you choose {reversedict[you]}\ncomputer choose {reversedict[computer]}")
if(computer==you):
    print("its a draw ")
else:
     if((computer-you)==-1 or(computer-you)==2 ):
         print("you loose")
     else:
         print("you win")
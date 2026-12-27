import random
guess=6
coolnumber=random.randint(1, 100)
print ("guess a number through 1-100")
while(0<guess):
    answer=input("number ")
    if answer.isnumeric():
        guess=guess-1
        print(answer)
        if int(answer)==coolnumber:
            print("you win")
            print(coolnumber)
            break 
        if int(answer)<coolnumber:
             print("wrong bigger")
             print  (str (guess)+" remaining")
        if int(answer)>coolnumber:
          print("wrong smaller")
          print (str (guess)+" remaining")
    else:
        print("numbers only guess again")   
if int(answer)!=coolnumber:
      print ("you lose")
      print(coolnumber)
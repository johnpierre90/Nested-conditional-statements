print("Select your ride: ")
print("1. Bike")
print("2. Car")

#stale Input of numher 1 or 2
#selact your ride
choice = int(input("Enter your choice: ") )

#User entering option 1
if( choice == 1 ): #condition 1 outer If statement:
    print( "what type of bike? " )
    print("1.Scooty")
    print("2.Scooter\n")

    #ComtilLun for slecting th type of bike
    choice2=int(input("Enter you choice2: "))
    if choice2 == 1: #innerer If statenent
        print("you have selected scooty")
    else:
        print("you have selected scooter")
  
#User entering option 2
elif(choice == 2): #condition 2 outer If statement
    print("What type of car?")
    print("1.Sedan")
    print("2.XUV")
    choice3 = int(input("Enter your choice3: "))

    if choice3 == 1: #inner if statement
        print("you have selected sedan")
    else:
        print("you have selected XUV")

else:
    print("Wrong Choice!")

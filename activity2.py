mc = input("please enter if you have medical clause by saying Y/y/yes or N/n/no: ")
if mc == "Y" or mc=="y" or mc=="yes":
    print("allowed")
elif mc == "N" or mc=="n" or mc=="no":
    ap=float(input("enter attendance rate: "))
    if ap>=80:
        print("allowed")
    else:
        print("denied")
else:
    print("please enter Y/y/yes or N/n/no")
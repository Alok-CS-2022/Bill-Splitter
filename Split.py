money = True

while money: 
    total_bill = float(input("Enter original amount of item: "))
    split = int(input("Number of people you want to split bill : "))
    
    each_split = total_bill / split
    print(f"The total bill is $ {round(total_bill,2)} and each person should pay ${round(each_split,2)}")
    
    while True:  # This line is now aligned with the lines above.
        status = input("Press 1 to continue or 0 to exit: ")
        if status == "1":
            break
        elif status == "0":
            print("Program ends")
            money = False
            break
        else:
            print("Invalid number entered")
grade: int = int(input("Enter your grade: "))
if grade < 0 or grade > 100:
    print("Invalid grade")
else:
    if grade < 55:
        print("Not enough")
    else:
        if grade < 65:
            print("Enough")
        else:
            if grade < 75:
                print("Almost good")
            else:
                if grade < 85:
                    print("Good")
                else:
                    if grade < 95:
                        print("very good")
                    else:
                        print("Excellent")
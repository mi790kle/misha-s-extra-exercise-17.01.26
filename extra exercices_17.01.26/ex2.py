earnings: int = int(input("Enter your earnings: "))
if earnings > 23000:
    sum1 = 23000
    if earnings > 46000:
        sum2 = 23000
        if earnings > 120000:
            sum3 = 74000
            if earnings > 220000:
                sum4 = 100000
                sum5 = earnings - 220000
                print ("tax payment: ", (sum1 * 0.9) + (sum2 * 0.8) + (sum3 * 0.7) + (sum4 *0.6) + (sum5 * 0.5))
            else:
                sum4 = earnings - 120000
                print("tax payment: ", (sum1 * 0.9) + (sum2 * 0.8) + (sum3 * 0.7) + (sum4 * 0.6))
        else:
            sum3 = earnings - 46000
            print("tax payment: ", (sum1 * 0.9) + (sum2 * 0.8) + (sum3 * 0.7))
    else:
        sum2 = earnings - 23000
        print("tax payment: ", (sum1 * 0.9) + (sum2 * 0.8))
else:
    print("tax payment: ", earnings * 0.9)

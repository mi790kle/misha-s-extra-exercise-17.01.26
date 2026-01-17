name: str = input("workers name: ")
sallary: int = int(input("sallary: "))
if sallary * 1.1 > 6000:
    print(name, "has 5% raise. Final sallery is ", sallary * 1.05)
else:
    print(name, "has 10% raise. Final sallery is ", sallary * 1.1)

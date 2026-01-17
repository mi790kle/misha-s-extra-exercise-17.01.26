a: int = int(input("Enter a number: "))
b: int = int(input("Enter another number: "))
c: int = int(input("Enter another number: "))
if a < b:
    if b < c:
        print(a, b, c)
    else:
        if a < c:
            print(a, c, b)
        else:
            print(c, a, b)
else:
    if a < c:
        print(b, a, c)
    else:
        if b < c:
            print(b, c, a)
        else:
            print(c, b, a)
